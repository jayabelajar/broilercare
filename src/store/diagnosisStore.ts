import { create } from 'zustand';
import { Disease, Symptom, DiagnosticRule, DiseaseDiagnosisResult } from '../core/certainty-factor/types';
import { DISEASES, SYMPTOMS, DIAGNOSTIC_RULES, RESEARCH_SAMPLES } from '../data/knowledgeBase';
import { diagnoseDiseases } from '../core/certainty-factor/calculateCF';
import {
  initDatabase,
  dbLoginUser,
  dbRegisterUser,
  dbUpdateUserProfile,
  dbSaveDiagnosis,
  dbGetDiagnosisHistory,
  dbDeleteSingleDiagnosis,
  dbClearDiagnosisHistory,
  dbAddNotification,
  dbGetNotifications,
  dbMarkNotificationsRead,
  dbClearNotifications,
  dbSaveActiveSession,
  dbClearActiveSession,
  dbGetSavedSessionUser,
  dbGetPendingSyncQueue,
  dbGetMetadata,
  DBDiagnosisRecord,
  DBNotification,
  SyncStatus
} from '../database/db';
import {
  checkInternetConnection,
  getSyncConfig,
  saveSyncConfig,
  syncPendingDataWithBackend,
  SyncConfig,
  SyncRunResult
} from '../utils/syncService';

export interface UserProfile {
  id: string;
  name: string;
  farmName: string;
  email: string;
  location?: string;
  avatar?: string;
}

export interface HistoryRecord {
  id: string;
  userId: string;
  date: string;
  time: string;
  diseaseName: string;
  diseaseId: string;
  percentage: number;
  symptomsCount: number;
  riskLevel: string;
  cageName?: string;
  chickenAge?: number;
  populationCount?: number;
  notes?: string;
  createdTimestamp?: number;
  syncStatus?: SyncStatus;
  syncedAt?: string | null;
  remoteId?: string | null;
}

export interface FlockInfo {
  cageName: string;
  chickenAge: number | null;
  populationCount: number | null;
  affectedCount: number | null;
  notes: string;
}

export type TabKey = 'beranda' | 'katalog' | 'diagnosis' | 'riwayat' | 'profil';
export type ActiveScreen =
  | 'onboarding'
  | 'auth'
  | 'main'
  | 'diagnosis_info'
  | 'diagnosis_symptoms'
  | 'diagnosis_confidence'
  | 'diagnosis_result';

function mapDBRecordToHistory(h: DBDiagnosisRecord): HistoryRecord {
  return {
    id: h.id,
    userId: h.user_id,
    date: h.date,
    time: h.time,
    diseaseName: h.disease_name,
    diseaseId: h.disease_id,
    percentage: h.percentage,
    symptomsCount: h.symptoms_count,
    riskLevel: h.risk_level,
    cageName: h.cage_name || 'Kandang Utama',
    chickenAge: h.chicken_age,
    populationCount: h.population_count,
    notes: h.notes,
    createdTimestamp: h.created_timestamp,
    syncStatus: h.sync_status || 'PENDING_SYNC',
    syncedAt: h.synced_at || null,
    remoteId: h.remote_id || null
  };
}

interface DiagnosisState {
  hasOnboarded: boolean;
  user: UserProfile | null;
  rememberSession: boolean;
  activeTab: TabKey;
  activeScreen: ActiveScreen;
  flockInfo: FlockInfo;
  selectedSymptoms: string[];
  confidenceValues: Record<string, number>; // symptomId -> cfUser
  selectedCategory: string;
  diagnosisResults: DiseaseDiagnosisResult[] | null;
  history: HistoryRecord[];
  notifications: DBNotification[];
  isNotificationModalOpen: boolean;
  selectedDiseaseDetail: Disease | null;
  isTestBenchOpen: boolean;
  offlineNotification: string | null;
  isDBReady: boolean;

  // Dynamic Knowledge Base (synced with Next.js Admin Panel & Supabase)
  diseasesList: Disease[];
  symptomsList: Symptom[];
  rulesList: DiagnosticRule[];

  // Cloud Sync State
  isOnline: boolean;
  isSyncing: boolean;
  pendingSyncCount: number;
  lastSyncedAt: string | null;
  syncConfig: SyncConfig;

  // Actions
  initAppDB: () => Promise<void>;
  finishOnboarding: () => void;
  setRememberSession: (remember: boolean) => void;
  login: (email: string, password?: string, rememberSession?: boolean) => Promise<{ success: boolean; message?: string }>;
  register: (name: string, farmName: string, email: string, password?: string, avatar?: string, rememberSession?: boolean) => Promise<{ success: boolean; message?: string }>;
  updateProfile: (name: string, farmName: string, avatar?: string) => Promise<boolean>;
  guestLogin: (rememberSession?: boolean) => Promise<void>;
  logout: () => Promise<void>;
  setActiveTab: (tab: TabKey) => void;
  setActiveScreen: (screen: ActiveScreen) => void;
  setFlockInfo: (info: Partial<FlockInfo>) => void;
  resetFlockInfo: () => void;
  setSelectedCategory: (cat: string) => void;
  toggleSymptom: (symptomId: string) => void;
  setSymptomConfidence: (symptomId: string, value: number) => void;
  clearSymptoms: () => void;
  calculateResult: () => Promise<void>;
  openDiseaseDetail: (disease: Disease) => void;
  closeDiseaseDetail: () => void;
  openTestBench: () => void;
  closeTestBench: () => void;
  openNotificationModal: () => void;
  closeNotificationModal: () => void;
  markNotificationsRead: () => Promise<void>;
  clearNotifications: () => Promise<void>;
  runTestSample: (sampleId: number) => void;
  deleteHistoryItem: (id: string) => Promise<void>;
  clearHistory: () => Promise<void>;
  refreshHistory: () => Promise<void>;
  resetAll: () => Promise<void>;
  dismissNotification: () => void;

  // Cloud Sync Actions
  checkConnectivityAndSync: (silent?: boolean) => Promise<SyncRunResult | null>;
  syncNow: () => Promise<SyncRunResult>;
  updateSyncSettings: (config: Partial<SyncConfig>) => Promise<void>;
  refreshSyncStats: () => Promise<void>;
}

export const useDiagnosisStore = create<DiagnosisState>((set, get) => ({
  // Default on fresh app start / reload: start at Onboarding unless a saved login session exists in SQLite
  hasOnboarded: false,
  user: null,
  rememberSession: true,
  activeTab: 'beranda',
  activeScreen: 'onboarding',
  flockInfo: {
    cageName: 'Kandang 1',
    chickenAge: 21,
    populationCount: 5000,
    affectedCount: 25,
    notes: ''
  },
  selectedSymptoms: [],
  confidenceValues: {},
  selectedCategory: 'SEMUA',
  diagnosisResults: null,
  offlineNotification: null,
  isNotificationModalOpen: false,
  isDBReady: false,
  notifications: [],
  history: [],
  selectedDiseaseDetail: null,
  isTestBenchOpen: false,

  // Initial local knowledge base (updated dynamically when synced with Next.js / Supabase)
  diseasesList: DISEASES,
  symptomsList: SYMPTOMS,
  rulesList: DIAGNOSTIC_RULES,

  // Cloud Sync initial state
  isOnline: false,
  isSyncing: false,
  pendingSyncCount: 0,
  lastSyncedAt: null,
  syncConfig: {
    endpointUrl: 'http://localhost:3000/api/v1/sync',
    apiKey: 'sb_publishable_7mbXpTI_TFXr7gFYzlVlkQ_xpYcSq2q',
    autoSync: true
  },

  initAppDB: async () => {
    try {
      await initDatabase();

      const savedSessionUser = await dbGetSavedSessionUser();
      const syncCfg = await getSyncConfig();
      const lastSync = await dbGetMetadata('last_sync_timestamp');
      const pendingQueue = await dbGetPendingSyncQueue();

      if (savedSessionUser) {
        const restoredProfile: UserProfile = {
          id: savedSessionUser.id,
          name: savedSessionUser.name,
          farmName: savedSessionUser.farm_name,
          email: savedSessionUser.email,
          avatar: savedSessionUser.avatar || '👨‍🌾'
        };
        const dbHistory = await dbGetDiagnosisHistory(restoredProfile.id);
        const dbNotifs = await dbGetNotifications(restoredProfile.id);

        set({
          isDBReady: true,
          hasOnboarded: true,
          user: restoredProfile,
          rememberSession: true,
          activeScreen: 'main',
          activeTab: 'beranda',
          history: dbHistory.map(mapDBRecordToHistory),
          notifications: dbNotifs,
          syncConfig: syncCfg,
          lastSyncedAt: lastSync,
          pendingSyncCount: pendingQueue.length
        });
      } else {
        // No saved session -> always show Onboarding first on app launch / reload
        set({
          isDBReady: true,
          hasOnboarded: false,
          user: null,
          activeScreen: 'onboarding',
          activeTab: 'beranda',
          syncConfig: syncCfg,
          lastSyncedAt: lastSync,
          pendingSyncCount: pendingQueue.length
        });
      }

      // Check internet connection & trigger background auto-sync if enabled
      get().checkConnectivityAndSync(true);
    } catch (err) {
      console.warn('[Store] DB Init error:', err);
      set({
        isDBReady: true,
        hasOnboarded: false,
        user: null,
        activeScreen: 'onboarding'
      });
    }
  },

  finishOnboarding: () => {
    const { user } = get();
    set({
      hasOnboarded: true,
      activeScreen: user ? 'main' : 'auth',
      activeTab: 'beranda'
    });
  },

  setRememberSession: (remember) => set({ rememberSession: remember }),

  login: async (email, password = '', rememberSessionArg) => {
    try {
      const remember = rememberSessionArg ?? get().rememberSession;
      const res = await dbLoginUser(email, password);
      if (res.success && res.user) {
        const u = res.user;
        const profile: UserProfile = {
          id: u.id,
          name: u.name,
          farmName: u.farm_name,
          email: u.email,
          avatar: u.avatar || '👨‍🌾'
        };

        await dbSaveActiveSession(profile.id, remember);

        const dbHistory = await dbGetDiagnosisHistory(profile.id);
        const dbNotifs = await dbGetNotifications(profile.id);
        const pendingQueue = await dbGetPendingSyncQueue();

        set({
          hasOnboarded: true,
          user: profile,
          rememberSession: remember,
          activeScreen: 'main',
          activeTab: 'beranda',
          history: dbHistory.map(mapDBRecordToHistory),
          notifications: dbNotifs,
          pendingSyncCount: pendingQueue.length,
          offlineNotification: remember
            ? `Sesi disimpan. Selamat datang kembali, ${profile.name}`
            : `Selamat datang kembali, ${profile.name} (Sesi sekali pakai)`
        });

        // Auto-sync in background if internet is available
        get().checkConnectivityAndSync(true);
        return { success: true };
      }
      return { success: false, message: res.message || 'Gagal masuk akun' };
    } catch (e: any) {
      return { success: false, message: e.message || 'Terjadi kesalahan' };
    }
  },

  register: async (name, farmName, email, password = '123456', avatar = '👨‍🌾', rememberSessionArg) => {
    try {
      const remember = rememberSessionArg ?? get().rememberSession;
      const res = await dbRegisterUser(name, farmName, email, password, avatar);
      if (res.success && res.user) {
        const u = res.user;
        const profile: UserProfile = {
          id: u.id,
          name: u.name,
          farmName: u.farm_name,
          email: u.email,
          avatar: u.avatar || avatar
        };

        await dbSaveActiveSession(profile.id, remember);

        await dbAddNotification(
          profile.id,
          'Akun Berhasil Didaftarkan',
          `Selamat datang di BroilerCare, ${profile.name}! Peternakan ${profile.farmName} siap didiagnosis & disinkronkan.`,
          'system'
        );
        const dbNotifs = await dbGetNotifications(profile.id);
        const pendingQueue = await dbGetPendingSyncQueue();

        set({
          hasOnboarded: true,
          user: profile,
          rememberSession: remember,
          activeScreen: 'main',
          activeTab: 'beranda',
          history: [],
          notifications: dbNotifs,
          pendingSyncCount: pendingQueue.length,
          offlineNotification: `Pendaftaran berhasil. Selamat datang, ${profile.name}`
        });

        get().checkConnectivityAndSync(true);
        return { success: true };
      }
      return { success: false, message: res.message || 'Gagal mendaftar' };
    } catch (e: any) {
      return { success: false, message: e.message || 'Terjadi kesalahan' };
    }
  },

  updateProfile: async (name, farmName, avatar) => {
    const { user } = get();
    if (!user) return false;
    try {
      await dbUpdateUserProfile(user.id, name, farmName, avatar);
      const pendingQueue = await dbGetPendingSyncQueue();
      set({
        user: {
          ...user,
          name,
          farmName,
          avatar: avatar || user.avatar
        },
        pendingSyncCount: pendingQueue.length,
        offlineNotification: 'Profil peternak diperbarui & dijadwalkan sinkronisasi'
      });
      get().checkConnectivityAndSync(true);
      return true;
    } catch (e) {
      return false;
    }
  },

  guestLogin: async (rememberSessionArg) => {
    const remember = rememberSessionArg ?? false;
    await dbSaveActiveSession('GUEST', remember);
    const dbHistory = await dbGetDiagnosisHistory('USR-SEED-01');
    set({
      hasOnboarded: true,
      rememberSession: remember,
      user: {
        id: 'GUEST',
        name: 'Tamu (Peternak)',
        farmName: 'Mode Tamu Offline',
        email: 'tamu@broilercare.local',
        avatar: '🐥'
      },
      history: dbHistory.map(mapDBRecordToHistory),
      activeScreen: 'main',
      activeTab: 'beranda',
      offlineNotification: 'Masuk sebagai Mode Tamu Offline'
    });
  },

  logout: async () => {
    await dbClearActiveSession();
    set({
      user: null,
      activeScreen: 'auth'
    });
  },

  setActiveTab: (tab) => set({ activeTab: tab, activeScreen: 'main' }),
  setActiveScreen: (screen) => set({ activeScreen: screen }),
  setFlockInfo: (info) =>
    set((state) => ({
      flockInfo: { ...state.flockInfo, ...info }
    })),
  resetFlockInfo: () =>
    set({
      flockInfo: {
        cageName: 'Kandang 1',
        chickenAge: 21,
        populationCount: 5000,
        affectedCount: 25,
        notes: ''
      }
    }),
  setSelectedCategory: (cat) => set({ selectedCategory: cat }),

  toggleSymptom: (symptomId) => {
    const { selectedSymptoms, confidenceValues } = get();
    const exists = selectedSymptoms.includes(symptomId);
    if (exists) {
      const nextSymptoms = selectedSymptoms.filter((id) => id !== symptomId);
      const nextConf = { ...confidenceValues };
      delete nextConf[symptomId];
      set({ selectedSymptoms: nextSymptoms, confidenceValues: nextConf });
    } else {
      set({
        selectedSymptoms: [...selectedSymptoms, symptomId],
        confidenceValues: { ...confidenceValues, [symptomId]: 0.8 }
      });
    }
  },

  setSymptomConfidence: (symptomId, value) => {
    const { confidenceValues } = get();
    set({
      confidenceValues: { ...confidenceValues, [symptomId]: value }
    });
  },

  clearSymptoms: () => set({ selectedSymptoms: [], confidenceValues: {} }),

  calculateResult: async () => {
    const { selectedSymptoms, confidenceValues, history, user, flockInfo, diseasesList, rulesList } = get();
    const selections = selectedSymptoms.map((id) => ({
      symptomId: id,
      userConfidence: confidenceValues[id] ?? 0.8
    }));

    const results = diagnoseDiseases(diseasesList, rulesList, selections);

    if (results.length > 0) {
      const primary = results[0];
      const now = new Date();
      const currentUserId = user ? user.id : 'GUEST';
      const recordId = `HIST-${Date.now()}`;

      const newHistoryItem: HistoryRecord = {
        id: recordId,
        userId: currentUserId,
        date: now.toLocaleDateString('id-ID', { day: 'numeric', month: 'short', year: 'numeric' }),
        time: now.toLocaleTimeString('id-ID', { hour: '2-digit', minute: '2-digit' }),
        diseaseName: primary.disease.name,
        diseaseId: primary.disease.id,
        percentage: primary.percentage,
        symptomsCount: primary.matchedRules.length,
        riskLevel: primary.disease.riskLevel,
        cageName: flockInfo.cageName || 'Kandang Utama',
        chickenAge: flockInfo.chickenAge ?? undefined,
        populationCount: flockInfo.populationCount ?? undefined,
        notes: flockInfo.notes || undefined,
        createdTimestamp: now.getTime(),
        syncStatus: 'PENDING_SYNC'
      };

      // Save to SQLite & enqueue for backend sync
      await dbSaveDiagnosis({
        id: newHistoryItem.id,
        user_id: newHistoryItem.userId,
        date: newHistoryItem.date,
        time: newHistoryItem.time,
        disease_name: newHistoryItem.diseaseName,
        disease_id: newHistoryItem.diseaseId,
        percentage: newHistoryItem.percentage,
        symptoms_count: newHistoryItem.symptomsCount,
        risk_level: newHistoryItem.riskLevel,
        cage_name: newHistoryItem.cageName,
        chicken_age: newHistoryItem.chickenAge,
        population_count: newHistoryItem.populationCount,
        notes: newHistoryItem.notes,
        created_timestamp: now.getTime(),
        sync_status: 'PENDING_SYNC'
      });

      // Add Notification to SQLite
      await dbAddNotification(
        currentUserId,
        `Diagnosis Selesai: ${primary.disease.name}`,
        `Terindikasi ${primary.disease.name} (${primary.percentage}%) pada ${newHistoryItem.cageName} berdasarkan ${primary.matchedRules.length} gejala.`,
        'diagnosis'
      );

      const updatedNotifs = await dbGetNotifications(currentUserId);
      const pendingQueue = await dbGetPendingSyncQueue();

      set({
        diagnosisResults: results,
        activeScreen: 'diagnosis_result',
        history: [newHistoryItem, ...history.slice(0, 50)],
        notifications: updatedNotifs,
        pendingSyncCount: pendingQueue.length,
        offlineNotification: `Diagnosis Selesai: ${primary.disease.name} (${primary.percentage}%)`
      });

      // Attempt background auto-sync if device has internet connection
      if (get().syncConfig.autoSync) {
        get().checkConnectivityAndSync(true);
      }
    } else {
      set({
        diagnosisResults: [],
        activeScreen: 'diagnosis_result',
        offlineNotification: 'Gejala tidak cocok dengan basis aturan'
      });
    }
  },

  openNotificationModal: () => set({ isNotificationModalOpen: true }),
  closeNotificationModal: () => set({ isNotificationModalOpen: false }),

  markNotificationsRead: async () => {
    const { user } = get();
    await dbMarkNotificationsRead(user?.id);
    const updated = await dbGetNotifications(user?.id);
    set({ notifications: updated });
  },

  clearNotifications: async () => {
    const { user } = get();
    await dbClearNotifications(user?.id);
    set({ notifications: [] });
  },

  dismissNotification: () => set({ offlineNotification: null }),
  openDiseaseDetail: (disease) => set({ selectedDiseaseDetail: disease }),
  closeDiseaseDetail: () => set({ selectedDiseaseDetail: null }),
  openTestBench: () => set({ isTestBenchOpen: true }),
  closeTestBench: () => set({ isTestBenchOpen: false }),

  runTestSample: (sampleId) => {
    const sample = RESEARCH_SAMPLES.find((s) => s.id === sampleId);
    if (!sample) return;

    const conf: Record<string, number> = {};
    sample.symptoms.forEach((s) => {
      conf[s] = 0.8;
    });

    set({
      selectedSymptoms: sample.symptoms,
      confidenceValues: conf,
      isTestBenchOpen: false
    });

    get().calculateResult();
  },

  deleteHistoryItem: async (id: string) => {
    await dbDeleteSingleDiagnosis(id);
    const { history } = get();
    const pendingQueue = await dbGetPendingSyncQueue();
    set({
      history: history.filter((h) => h.id !== id),
      pendingSyncCount: pendingQueue.length,
      offlineNotification: 'Catatan diagnosis berhasil dihapus'
    });
  },

  clearHistory: async () => {
    const { user } = get();
    await dbClearDiagnosisHistory(user?.id);
    set({ history: [] });
  },

  refreshHistory: async () => {
    const { user } = get();
    const records = await dbGetDiagnosisHistory(user?.id);
    const pendingQueue = await dbGetPendingSyncQueue();
    set({
      history: records.map(mapDBRecordToHistory),
      pendingSyncCount: pendingQueue.length
    });
  },

  resetAll: async () => {
    const { user } = get();
    await dbClearDiagnosisHistory(user?.id);
    await dbClearNotifications(user?.id);
    await dbClearActiveSession();
    set({
      hasOnboarded: false,
      user: null,
      rememberSession: true,
      activeTab: 'beranda',
      activeScreen: 'onboarding',
      flockInfo: {
        cageName: 'Kandang 1',
        chickenAge: 21,
        populationCount: 5000,
        affectedCount: 25,
        notes: ''
      },
      selectedSymptoms: [],
      confidenceValues: {},
      diagnosisResults: null,
      history: [],
      notifications: [],
      offlineNotification: null
    });
  },

  refreshSyncStats: async () => {
    const online = await checkInternetConnection();
    const pending = await dbGetPendingSyncQueue();
    const lastSync = await dbGetMetadata('last_sync_timestamp');
    set({
      isOnline: online,
      pendingSyncCount: pending.length,
      lastSyncedAt: lastSync
    });
  },

  checkConnectivityAndSync: async (silent = true) => {
    const online = await checkInternetConnection();
    const pendingBefore = await dbGetPendingSyncQueue();
    set({ isOnline: online, pendingSyncCount: pendingBefore.length });

    const { syncConfig, isSyncing } = get();
    if (!online || isSyncing) {
      return null;
    }

    if (syncConfig.autoSync && pendingBefore.length > 0) {
      return await get().syncNow();
    }

    if (!silent) {
      set({
        offlineNotification: online
          ? 'Terhubung ke internet. Server backend siap sinkronisasi.'
          : 'Mode Offline aktif. Data disimpan di SQLite lokal.'
      });
    }
    return null;
  },

  syncNow: async () => {
    const { user } = get();
    set({ isSyncing: true });
    try {
      const result = await syncPendingDataWithBackend(user?.id);
      const records = await dbGetDiagnosisHistory(user?.id);
      const pendingAfter = await dbGetPendingSyncQueue();
      const lastSync = await dbGetMetadata('last_sync_timestamp');

      const kbUpdates: Partial<DiagnosisState> = {};
      if (result.remoteKnowledgeBase) {
        if (result.remoteKnowledgeBase.diseases?.length) {
          kbUpdates.diseasesList = result.remoteKnowledgeBase.diseases;
        }
        if (result.remoteKnowledgeBase.symptoms?.length) {
          kbUpdates.symptomsList = result.remoteKnowledgeBase.symptoms;
        }
        if (result.remoteKnowledgeBase.rules?.length) {
          kbUpdates.rulesList = result.remoteKnowledgeBase.rules;
        }
      }

      set({
        ...kbUpdates,
        isSyncing: false,
        isOnline: result.online,
        pendingSyncCount: pendingAfter.length,
        lastSyncedAt: lastSync || result.timestamp,
        history: records.map(mapDBRecordToHistory),
        offlineNotification: result.message
      });
      return result;
    } catch (err: any) {
      set({
        isSyncing: false,
        offlineNotification: err?.message || 'Gagal melakukan sinkronisasi dengan server backend'
      });
      return {
        online: false,
        totalProcessed: 0,
        syncedCount: 0,
        failedCount: 0,
        timestamp: '-',
        message: 'Gagal melakukan sinkronisasi'
      };
    }
  },

  updateSyncSettings: async (config) => {
    const updated = await saveSyncConfig(config);
    set({
      syncConfig: updated,
      offlineNotification: 'Konfigurasi sinkronisasi server backend disimpan'
    });
    if (updated.autoSync) {
      get().checkConnectivityAndSync(true);
    }
  }
}));
