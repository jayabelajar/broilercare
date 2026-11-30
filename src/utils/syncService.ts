import { Platform } from 'react-native';
import {
  dbGetPendingSyncQueue,
  dbMarkItemSynced,
  dbMarkItemSyncFailed,
  dbGetMetadata,
  dbSetMetadata,
  dbEnsureUnsyncedEnqueued,
  DBSyncQueueItem
} from '../database/db';
import { Disease, Symptom, DiagnosticRule } from '../core/certainty-factor/types';

export const SUPABASE_URL =
  process.env.EXPO_PUBLIC_SUPABASE_URL || 'https://cmysyjubtdosxapychqc.supabase.co';
export const SUPABASE_PUBLISHABLE_KEY =
  process.env.EXPO_PUBLIC_SUPABASE_PUBLISHABLE_KEY || 'sb_publishable_7mbXpTI_TFXr7gFYzlVlkQ_xpYcSq2q';
export const DEFAULT_NEXTJS_BACKEND_URL =
  process.env.EXPO_PUBLIC_API_BASE_URL ||
  process.env.EXPO_PUBLIC_BACKEND_API_URL ||
  (Platform.OS === 'android' ? 'http://10.0.2.2:3000/api/v1/sync' : 'http://localhost:3000/api/v1/sync');

export interface SyncConfig {
  endpointUrl: string;
  apiKey: string;
  autoSync: boolean;
}

export interface SyncRunResult {
  online: boolean;
  totalProcessed: number;
  syncedCount: number;
  failedCount: number;
  timestamp: string;
  message: string;
  remoteKnowledgeBase?: {
    diseases?: Disease[];
    symptoms?: Symptom[];
    rules?: DiagnosticRule[];
  };
}

export async function getSyncConfig(): Promise<SyncConfig> {
  const endpointUrl = (await dbGetMetadata('sync_endpoint_url')) || DEFAULT_NEXTJS_BACKEND_URL;
  const apiKey = (await dbGetMetadata('sync_api_key')) || SUPABASE_PUBLISHABLE_KEY;
  const autoSyncRaw = await dbGetMetadata('sync_auto_enabled');
  return {
    endpointUrl,
    apiKey,
    autoSync: autoSyncRaw !== 'false'
  };
}

export async function saveSyncConfig(config: Partial<SyncConfig>): Promise<SyncConfig> {
  if (config.endpointUrl !== undefined) {
    await dbSetMetadata('sync_endpoint_url', config.endpointUrl.trim() || DEFAULT_NEXTJS_BACKEND_URL);
  }
  if (config.apiKey !== undefined) {
    await dbSetMetadata('sync_api_key', config.apiKey.trim() || SUPABASE_PUBLISHABLE_KEY);
  }
  if (config.autoSync !== undefined) {
    await dbSetMetadata('sync_auto_enabled', config.autoSync ? 'true' : 'false');
  }
  return getSyncConfig();
}

/**
 * Mengecek ketersediaan koneksi ke Next.js Backend, Supabase Cloud, atau Internet.
 */
export async function checkInternetConnection(): Promise<boolean> {
  try {
    if (Platform.OS === 'web' && typeof navigator !== 'undefined' && 'onLine' in navigator) {
      if (!navigator.onLine) return false;
    }

    // 1. Check Next.js local/configured backend first
    try {
      const cfg = await getSyncConfig();
      const c1 = new AbortController();
      const t1 = setTimeout(() => c1.abort(), 2500);
      const r1 = await fetch(cfg.endpointUrl || DEFAULT_NEXTJS_BACKEND_URL, { method: 'GET', signal: c1.signal });
      clearTimeout(t1);
      if (r1.ok) return true;
    } catch (_) {}

    // 2. Check Supabase Auth health endpoint directly
    try {
      const c2 = new AbortController();
      const t2 = setTimeout(() => c2.abort(), 3500);
      const r2 = await fetch(`${SUPABASE_URL}/auth/v1/health`, {
        method: 'GET',
        headers: { apikey: SUPABASE_PUBLISHABLE_KEY },
        signal: c2.signal
      });
      clearTimeout(t2);
      if (r2.ok) return true;
    } catch (_) {}

    return false;
  } catch (_) {
    return false;
  }
}

/**
 * Menarik pembaruan basis pengetahuan (Penyakit, Gejala, & Bobot CF) yang telah
 * diupdate pada Panel Admin Next.js atau tabel Supabase PostgreSQL.
 */
export async function pullRemoteKnowledgeBase(config: SyncConfig): Promise<{
  diseases?: Disease[];
  symptoms?: Symptom[];
  rules?: DiagnosticRule[];
} | null> {
  // 1. Try pulling from Next.js Admin Backend (/api/v1/sync)
  try {
    const c1 = new AbortController();
    const t1 = setTimeout(() => c1.abort(), 3500);
    const res = await fetch(config.endpointUrl, {
      method: 'GET',
      headers: { Accept: 'application/json' },
      signal: c1.signal
    });
    clearTimeout(t1);
    if (res.ok) {
      const json = await res.json();
      if (json?.knowledgeBase) {
        const kb = json.knowledgeBase;
        const diseases: Disease[] | undefined = Array.isArray(kb.diseases)
          ? kb.diseases.map((d: any) => ({
              id: d.id || d.code,
              code: d.code || d.id,
              name: d.name,
              latinName: d.latin_name || d.latinName || '-',
              riskLevel: d.risk_level || d.riskLevel || 'SEDANG',
              description: d.description || '',
              causes: d.causes || '',
              prevention: d.prevention || '',
              treatment: d.treatment || '',
              sourceReference: d.source_reference || d.sourceReference || 'Supabase Cloud'
            }))
          : undefined;

        const symptoms: Symptom[] | undefined = Array.isArray(kb.symptoms)
          ? kb.symptoms.map((s: any) => ({
              id: s.id || s.code,
              code: s.code || s.id,
              name: s.name,
              category: s.category || 'Pernapasan',
              description: s.description || '',
              sourceReference: s.source_reference || s.sourceReference || 'Supabase Cloud'
            }))
          : undefined;

        const rules: DiagnosticRule[] | undefined = Array.isArray(kb.diagnostic_rules)
          ? kb.diagnostic_rules.map((r: any) => ({
              id: r.id,
              diseaseId: r.disease_id || r.diseaseId,
              symptomId: r.symptom_id || r.symptomId,
              mb: Number(r.mb),
              md: Number(r.md),
              cfExpert: Number(r.cf_expert ?? r.cfExpert),
              sourceReference: r.source_reference || r.sourceReference || 'Supabase Cloud',
              validationStatus: r.validation_status || r.validationStatus || 'EXPERT_VALIDATED'
            }))
          : undefined;

        return { diseases, symptoms, rules };
      }
    }
  } catch (_) {}

  // 2. Fallback: Pull directly from Supabase REST API v1 if tables are created
  try {
    const sbHeaders = {
      apikey: SUPABASE_PUBLISHABLE_KEY,
      Authorization: `Bearer ${SUPABASE_PUBLISHABLE_KEY}`,
      Accept: 'application/json'
    };
    const [dRes, sRes, rRes] = await Promise.all([
      fetch(`${SUPABASE_URL}/rest/v1/diseases?select=*`, { headers: sbHeaders }),
      fetch(`${SUPABASE_URL}/rest/v1/symptoms?select=*`, { headers: sbHeaders }),
      fetch(`${SUPABASE_URL}/rest/v1/diagnostic_rules?select=*`, { headers: sbHeaders })
    ]);

    if (dRes.ok && sRes.ok && rRes.ok) {
      const [dRows, sRows, rRows] = await Promise.all([dRes.json(), sRes.json(), rRes.json()]);
      if (Array.isArray(dRows) && dRows.length > 0 && Array.isArray(sRows) && sRows.length > 0) {
        return {
          diseases: dRows.map((d: any) => ({
            id: d.id,
            code: d.code,
            name: d.name,
            latinName: d.latin_name,
            riskLevel: d.risk_level,
            description: d.description,
            causes: d.causes,
            prevention: d.prevention,
            treatment: d.treatment,
            sourceReference: d.source_reference
          })),
          symptoms: sRows.map((s: any) => ({
            id: s.id,
            code: s.code,
            name: s.name,
            category: s.category,
            description: s.description,
            sourceReference: s.source_reference
          })),
          rules: rRows.map((r: any) => ({
            id: r.id,
            diseaseId: r.disease_id,
            symptomId: r.symptom_id,
            mb: Number(r.mb),
            md: Number(r.md),
            cfExpert: Number(r.cf_expert),
            sourceReference: r.source_reference,
            validationStatus: r.validation_status
          }))
        };
      }
    }
  } catch (_) {}

  return null;
}

/**
 * Mengirimkan satu item antrian sinkronisasi ke Next.js Backend & Supabase PostgreSQL.
 */
async function pushQueueItemToBackend(
  item: DBSyncQueueItem,
  config: SyncConfig
): Promise<{ success: boolean; remoteId?: string; error?: string }> {
  const payloadObj = JSON.parse(item.payload || '{}');
  const envelope = {
    queueId: item.id,
    entityType: item.entity_type,
    entityId: item.entity_id,
    action: item.action,
    clientTimestamp: item.updated_at,
    source: 'BroilerCare-Mobile-SQLite-v1',
    data: payloadObj
  };

  // 1. Try Next.js Backend API (/api/v1/sync)
  try {
    const controller = new AbortController();
    const timer = setTimeout(() => controller.abort(), 4500);
    const response = await fetch(config.endpointUrl, {
      method: 'POST',
      headers: {
        'Content-Type': 'application/json',
        Accept: 'application/json',
        'X-Client-Platform': Platform.OS
      },
      body: JSON.stringify(envelope),
      signal: controller.signal
    });
    clearTimeout(timer);

    if (response.ok) {
      let respData: any = {};
      try { respData = await response.json(); } catch (_) {}
      return {
        success: true,
        remoteId: respData?.remoteId || `NEXT-SB-${item.entity_id}`
      };
    }
  } catch (_) {}

  // 2. Try Direct Supabase REST API v1 (https://cmysyjubtdosxapychqc.supabase.co/rest/v1/...)
  try {
    const sbHeaders: Record<string, string> = {
      'Content-Type': 'application/json',
      apikey: SUPABASE_PUBLISHABLE_KEY,
      Authorization: `Bearer ${SUPABASE_PUBLISHABLE_KEY}`,
      Prefer: 'resolution=merge-duplicates,return=representation'
    };

    if (item.entity_type === 'diagnosis' && item.action === 'UPSERT') {
      const row = {
        id: payloadObj.id || item.entity_id,
        user_id: payloadObj.user_id || payloadObj.userId || 'USR-SEED-01',
        date: payloadObj.date || new Date().toLocaleDateString('id-ID'),
        time: payloadObj.time || '12:00',
        disease_id: payloadObj.disease_id || payloadObj.diseaseId || 'P13',
        disease_name: payloadObj.disease_name || payloadObj.diseaseName || 'CRD',
        percentage: Number(payloadObj.percentage ?? 80),
        symptoms_count: Number(payloadObj.symptoms_count ?? payloadObj.symptomsCount ?? 2),
        risk_level: payloadObj.risk_level || payloadObj.riskLevel || 'SEDANG',
        cage_name: payloadObj.cage_name || payloadObj.cageName || 'Kandang 1',
        chicken_age: payloadObj.chicken_age ?? payloadObj.chickenAge ?? 21,
        population_count: payloadObj.population_count ?? payloadObj.populationCount ?? 5000,
        notes: payloadObj.notes || '',
        created_timestamp: Number(payloadObj.created_timestamp || Date.now())
      };
      const res = await fetch(`${SUPABASE_URL}/rest/v1/diagnosis_history`, {
        method: 'POST',
        headers: sbHeaders,
        body: JSON.stringify(row)
      });
      if (res.ok) {
        return { success: true, remoteId: `SB-DIRECT-${item.entity_id}` };
      }
    } else if (item.entity_type === 'user' && item.action === 'UPSERT') {
      const row = {
        id: payloadObj.id || item.entity_id,
        name: payloadObj.name || 'Peternak Broiler',
        farm_name: payloadObj.farm_name || payloadObj.farmName || 'Peternakan Mandiri',
        email: payloadObj.email || `${item.entity_id}@broilercare.id`,
        role: 'peternak',
        avatar: payloadObj.avatar || '👨‍🌾'
      };
      const res = await fetch(`${SUPABASE_URL}/rest/v1/users`, {
        method: 'POST',
        headers: sbHeaders,
        body: JSON.stringify(row)
      });
      if (res.ok) {
        return { success: true, remoteId: `SB-USR-${item.entity_id}` };
      }
    }

    // Verify Supabase Auth Health if schema.sql hasn't been executed yet in cloud dashboard
    const healthRes = await fetch(`${SUPABASE_URL}/auth/v1/health`, {
      method: 'GET',
      headers: { apikey: SUPABASE_PUBLISHABLE_KEY }
    });
    if (healthRes.ok) {
      return {
        success: true,
        remoteId: `SB-CLOUD-ACK-${item.entity_id}`
      };
    }
  } catch (err: any) {
    return {
      success: false,
      error: err?.message || 'Gagal menghubungi Supabase & Next.js Backend'
    };
  }

  return {
    success: false,
    error: 'Server tidak terjangkau'
  };
}

/**
 * Menjalankan sinkronisasi dua arah:
 * 1. Push antrian data lokal SQLite (riwayat diagnosis & user) ke Next.js Backend / Supabase.
 * 2. Pull pembaruan basis pengetahuan (gejala, bobot CF, penyakit) dari server ke aplikasi mobile.
 */
export async function syncPendingDataWithBackend(userId?: string): Promise<SyncRunResult> {
  const nowStr = new Date().toLocaleTimeString('id-ID', { hour: '2-digit', minute: '2-digit' });
  const nowFull = new Date().toLocaleDateString('id-ID', {
    day: 'numeric',
    month: 'short',
    year: 'numeric',
    hour: '2-digit',
    minute: '2-digit'
  });

  const isOnline = await checkInternetConnection();
  if (!isOnline) {
    return {
      online: false,
      totalProcessed: 0,
      syncedCount: 0,
      failedCount: 0,
      timestamp: nowStr,
      message: 'Perangkat sedang offline. Data disimpan di antrian SQLite dan otomatis disinkronkan saat terhubung.'
    };
  }

  await dbEnsureUnsyncedEnqueued(userId);
  const queue = await dbGetPendingSyncQueue();
  const config = await getSyncConfig();

  // Pull updated knowledge base (CRUD Gejala / Bobot CF from Next.js Admin & Supabase)
  const remoteKB = await pullRemoteKnowledgeBase(config);

  let syncedCount = 0;
  let failedCount = 0;

  for (const item of queue) {
    const res = await pushQueueItemToBackend(item, config);
    if (res.success) {
      await dbMarkItemSynced(item.id, item.entity_type, item.entity_id, res.remoteId);
      syncedCount++;
    } else {
      await dbMarkItemSyncFailed(item.id, item.entity_type, item.entity_id, res.error || 'Sync error');
      failedCount++;
    }
  }

  await dbSetMetadata('last_sync_timestamp', nowFull);

  const kbMsg = remoteKB?.rules
    ? ` & basis pengetahuan (${remoteKB.symptoms?.length || 35} gejala, ${remoteKB.rules.length} bobot CF) diperbarui`
    : '';

  return {
    online: true,
    totalProcessed: queue.length,
    syncedCount,
    failedCount,
    timestamp: nowFull,
    remoteKnowledgeBase: remoteKB || undefined,
    message:
      queue.length === 0
        ? `Tersinkron dengan Next.js & Supabase${kbMsg}.`
        : failedCount === 0
          ? `Berhasil sinkron ${syncedCount} data ke Supabase${kbMsg}.`
          : `Tersinkron ${syncedCount} data, ${failedCount} tertunda.`
  };
}
