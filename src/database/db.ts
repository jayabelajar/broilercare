import * as SQLite from 'expo-sqlite';

export type SyncStatus = 'PENDING_SYNC' | 'SYNCED' | 'SYNC_FAILED';

export interface DBUser {
  id: string;
  name: string;
  farm_name: string;
  email: string;
  password?: string;
  avatar?: string;
  created_at: string;
  sync_status?: SyncStatus;
  synced_at?: string | null;
}

export interface DBDiagnosisRecord {
  id: string;
  user_id: string;
  date: string;
  time: string;
  disease_name: string;
  disease_id: string;
  percentage: number;
  symptoms_count: number;
  risk_level: string;
  cage_name?: string;
  chicken_age?: number;
  population_count?: number;
  notes?: string;
  created_timestamp: number;
  sync_status?: SyncStatus;
  synced_at?: string | null;
  remote_id?: string | null;
}

export interface DBNotification {
  id: string;
  user_id: string;
  title: string;
  message: string;
  date: string;
  time: string;
  is_read: number; // 0 or 1
  type: string;
  created_timestamp: number;
}

export interface DBSyncQueueItem {
  id: string;
  entity_type: 'user' | 'diagnosis' | 'delete_diagnosis';
  entity_id: string;
  action: 'UPSERT' | 'DELETE';
  payload: string; // JSON string
  status: 'PENDING' | 'SYNCED' | 'FAILED';
  retry_count: number;
  last_error?: string | null;
  created_at: number;
  updated_at: number;
}

let dbInstance: SQLite.SQLiteDatabase | null = null;

// In-memory fallback if SQLite fails in certain web environments
const memoryStore = {
  users: [] as DBUser[],
  history: [] as DBDiagnosisRecord[],
  notifications: [] as DBNotification[],
  metadata: {} as Record<string, string>,
  syncQueue: [] as DBSyncQueueItem[]
};

export async function getDB(): Promise<SQLite.SQLiteDatabase | null> {
  if (dbInstance) return dbInstance;
  try {
    dbInstance = await SQLite.openDatabaseAsync('broilercare.db');
    return dbInstance;
  } catch (err) {
    console.warn('[DB] Using fallback storage:', err);
    return null;
  }
}

export async function initDatabase(): Promise<void> {
  const db = await getDB();
  if (db) {
    await db.execAsync(`
      PRAGMA journal_mode = WAL;
      PRAGMA foreign_keys = ON;

      CREATE TABLE IF NOT EXISTS users (
        id TEXT PRIMARY KEY,
        name TEXT NOT NULL,
        farm_name TEXT NOT NULL,
        email TEXT UNIQUE NOT NULL,
        password TEXT NOT NULL,
        avatar TEXT,
        created_at TEXT NOT NULL,
        sync_status TEXT NOT NULL DEFAULT 'PENDING_SYNC',
        synced_at TEXT
      );

      CREATE TABLE IF NOT EXISTS diagnosis_history (
        id TEXT PRIMARY KEY,
        user_id TEXT NOT NULL,
        date TEXT NOT NULL,
        time TEXT NOT NULL,
        disease_name TEXT NOT NULL,
        disease_id TEXT NOT NULL,
        percentage REAL NOT NULL,
        symptoms_count INTEGER NOT NULL,
        risk_level TEXT NOT NULL,
        cage_name TEXT,
        chicken_age INTEGER,
        population_count INTEGER,
        notes TEXT,
        created_timestamp INTEGER NOT NULL,
        sync_status TEXT NOT NULL DEFAULT 'PENDING_SYNC',
        synced_at TEXT,
        remote_id TEXT
      );

      CREATE TABLE IF NOT EXISTS notifications (
        id TEXT PRIMARY KEY,
        user_id TEXT NOT NULL,
        title TEXT NOT NULL,
        message TEXT NOT NULL,
        date TEXT NOT NULL,
        time TEXT NOT NULL,
        is_read INTEGER NOT NULL DEFAULT 0,
        type TEXT NOT NULL DEFAULT 'diagnosis',
        created_timestamp INTEGER NOT NULL
      );

      CREATE TABLE IF NOT EXISTS app_metadata (
        key TEXT PRIMARY KEY,
        value TEXT NOT NULL
      );

      CREATE TABLE IF NOT EXISTS sync_queue (
        id TEXT PRIMARY KEY,
        entity_type TEXT NOT NULL,
        entity_id TEXT NOT NULL,
        action TEXT NOT NULL,
        payload TEXT NOT NULL,
        status TEXT NOT NULL DEFAULT 'PENDING',
        retry_count INTEGER NOT NULL DEFAULT 0,
        last_error TEXT,
        created_at INTEGER NOT NULL,
        updated_at INTEGER NOT NULL
      );

      CREATE INDEX IF NOT EXISTS idx_hist_user ON diagnosis_history (user_id);
      CREATE INDEX IF NOT EXISTS idx_hist_time ON diagnosis_history (created_timestamp);
      CREATE INDEX IF NOT EXISTS idx_hist_sync ON diagnosis_history (sync_status);
      CREATE INDEX IF NOT EXISTS idx_notif_user ON notifications (user_id);
      CREATE INDEX IF NOT EXISTS idx_sync_status ON sync_queue (status);
    `);

    // Safe column migrations for existing databases
    try { await db.execAsync('ALTER TABLE diagnosis_history ADD COLUMN cage_name TEXT;'); } catch (_) {}
    try { await db.execAsync('ALTER TABLE diagnosis_history ADD COLUMN chicken_age INTEGER;'); } catch (_) {}
    try { await db.execAsync('ALTER TABLE diagnosis_history ADD COLUMN population_count INTEGER;'); } catch (_) {}
    try { await db.execAsync('ALTER TABLE diagnosis_history ADD COLUMN notes TEXT;'); } catch (_) {}
    try { await db.execAsync("ALTER TABLE diagnosis_history ADD COLUMN sync_status TEXT NOT NULL DEFAULT 'PENDING_SYNC';"); } catch (_) {}
    try { await db.execAsync('ALTER TABLE diagnosis_history ADD COLUMN synced_at TEXT;'); } catch (_) {}
    try { await db.execAsync('ALTER TABLE diagnosis_history ADD COLUMN remote_id TEXT;'); } catch (_) {}
    try { await db.execAsync("ALTER TABLE users ADD COLUMN sync_status TEXT NOT NULL DEFAULT 'PENDING_SYNC';"); } catch (_) {}
    try { await db.execAsync('ALTER TABLE users ADD COLUMN synced_at TEXT;'); } catch (_) {}

    // Check if initial seed user exists
    const existingUser = await db.getFirstAsync<DBUser>('SELECT * FROM users LIMIT 1');
    if (!existingUser) {
      await db.runAsync(
        `INSERT INTO users (id, name, farm_name, email, password, avatar, created_at, sync_status)
         VALUES (?, ?, ?, ?, ?, ?, ?, ?)`,
        [
          'USR-SEED-01',
          'Budi Santoso',
          'Berkah Broiler Farm',
          'peternak@broilercare.id',
          '123456',
          '👨‍🌾',
          new Date().toISOString(),
          'PENDING_SYNC'
        ]
      );

      // Seed initial history item
      const now = new Date();
      await db.runAsync(
        `INSERT INTO diagnosis_history (id, user_id, date, time, disease_name, disease_id, percentage, symptoms_count, risk_level, cage_name, chicken_age, population_count, notes, created_timestamp, sync_status)
         VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)`,
        [
          'HIST-INIT-1',
          'USR-SEED-01',
          '8 Nov 2026',
          '18:30',
          'CRD (Chronic Respiratory Disease)',
          'P13',
          99,
          5,
          'SEDANG',
          'Kandang 1 - Postal',
          24,
          5000,
          'Ayam tampak lesu dan ngorok di malam hari saat suhu dingin',
          now.getTime() - 86400000,
          'PENDING_SYNC'
        ]
      );

      // Enqueue initial seed diagnosis for backend sync
      await dbEnqueueSyncItem(
        'diagnosis',
        'HIST-INIT-1',
        'UPSERT',
        JSON.stringify({
          id: 'HIST-INIT-1',
          user_id: 'USR-SEED-01',
          disease_id: 'P13',
          disease_name: 'CRD (Chronic Respiratory Disease)',
          percentage: 99,
          symptoms_count: 5,
          risk_level: 'SEDANG',
          cage_name: 'Kandang 1 - Postal',
          chicken_age: 24,
          population_count: 5000
        })
      );

      // Seed initial notification
      await db.runAsync(
        `INSERT INTO notifications (id, user_id, title, message, date, time, is_read, type, created_timestamp)
         VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?)`,
        [
          'NOTIF-INIT-1',
          'USR-SEED-01',
          'Selamat Datang di BroilerCare!',
          'Sistem siap membantu diagnosis kesehatan ayam broiler Anda dengan metode Certainty Factor & dukungan sinkronisasi cloud.',
          '8 Nov 2026',
          '18:30',
          0,
          'system',
          now.getTime()
        ]
      );
    }
  } else {
    if (memoryStore.users.length === 0) {
      memoryStore.users.push({
        id: 'USR-SEED-01',
        name: 'Budi Santoso',
        farm_name: 'Berkah Broiler Farm',
        email: 'peternak@broilercare.id',
        password: '123456',
        avatar: '👨‍🌾',
        created_at: new Date().toISOString(),
        sync_status: 'PENDING_SYNC'
      });
      memoryStore.history.push({
        id: 'HIST-INIT-1',
        user_id: 'USR-SEED-01',
        date: '8 Nov 2026',
        time: '18:30',
        disease_name: 'CRD (Chronic Respiratory Disease)',
        disease_id: 'P13',
        percentage: 99,
        symptoms_count: 5,
        risk_level: 'SEDANG',
        cage_name: 'Kandang 1 - Postal',
        chicken_age: 24,
        population_count: 5000,
        notes: 'Ayam tampak lesu dan ngorok di malam hari saat suhu dingin',
        created_timestamp: Date.now() - 86400000,
        sync_status: 'PENDING_SYNC'
      });
      memoryStore.notifications.push({
        id: 'NOTIF-INIT-1',
        user_id: 'USR-SEED-01',
        title: 'Selamat Datang di BroilerCare!',
        message: 'Sistem siap membantu diagnosis kesehatan ayam broiler Anda.',
        date: '8 Nov 2026',
        time: '18:30',
        is_read: 0,
        type: 'system',
        created_timestamp: Date.now()
      });
    }
  }
}

// ----------------- APP METADATA & SESSION PERSISTENCE -----------------

export async function dbGetMetadata(key: string): Promise<string | null> {
  const db = await getDB();
  if (db) {
    const row = await db.getFirstAsync<{ value: string }>(
      'SELECT value FROM app_metadata WHERE key = ?',
      [key]
    );
    return row ? row.value : null;
  }
  return memoryStore.metadata[key] ?? null;
}

export async function dbSetMetadata(key: string, value: string): Promise<void> {
  const db = await getDB();
  if (db) {
    await db.runAsync(
      `INSERT INTO app_metadata (key, value) VALUES (?, ?)
       ON CONFLICT(key) DO UPDATE SET value = excluded.value`,
      [key, value]
    );
  } else {
    memoryStore.metadata[key] = value;
  }
}

export async function dbDeleteMetadata(key: string): Promise<void> {
  const db = await getDB();
  if (db) {
    await db.runAsync('DELETE FROM app_metadata WHERE key = ?', [key]);
  } else {
    delete memoryStore.metadata[key];
  }
}

export async function dbSaveActiveSession(userId: string, rememberSession: boolean): Promise<void> {
  if (rememberSession) {
    await dbSetMetadata('active_session_user_id', userId);
    await dbSetMetadata('remember_session', 'true');
  } else {
    await dbDeleteMetadata('active_session_user_id');
    await dbSetMetadata('remember_session', 'false');
  }
}

export async function dbClearActiveSession(): Promise<void> {
  await dbDeleteMetadata('active_session_user_id');
  await dbSetMetadata('remember_session', 'false');
}

export async function dbGetSavedSessionUser(): Promise<DBUser | null> {
  const remember = await dbGetMetadata('remember_session');
  const savedUserId = await dbGetMetadata('active_session_user_id');
  if (remember !== 'true' || !savedUserId) {
    return null;
  }
  if (savedUserId === 'GUEST') {
    return {
      id: 'GUEST',
      name: 'Tamu (Peternak)',
      farm_name: 'Mode Tamu Offline',
      email: 'tamu@broilercare.local',
      avatar: '🐥',
      created_at: new Date().toISOString(),
      sync_status: 'SYNCED'
    };
  }
  const db = await getDB();
  if (db) {
    return await db.getFirstAsync<DBUser>('SELECT * FROM users WHERE id = ?', [savedUserId]);
  }
  return memoryStore.users.find((u) => u.id === savedUserId) || null;
}

// ----------------- USER AUTH & PROFILE -----------------

export async function dbRegisterUser(
  name: string,
  farmName: string,
  email: string,
  password = 'password123',
  avatar = '👨‍🌾'
): Promise<{ success: boolean; user?: DBUser; message?: string }> {
  const db = await getDB();
  const normalizedEmail = email.trim().toLowerCase();

  if (db) {
    const existing = await db.getFirstAsync<DBUser>(
      'SELECT id FROM users WHERE LOWER(email) = ?',
      [normalizedEmail]
    );
    if (existing) {
      return { success: false, message: 'Email sudah terdaftar. Silakan gunakan email lain atau masuk.' };
    }

    const newUser: DBUser = {
      id: `USR-${Date.now()}`,
      name: name.trim(),
      farm_name: farmName.trim(),
      email: normalizedEmail,
      password: password.trim(),
      avatar,
      created_at: new Date().toISOString(),
      sync_status: 'PENDING_SYNC'
    };

    await db.runAsync(
      `INSERT INTO users (id, name, farm_name, email, password, avatar, created_at, sync_status)
       VALUES (?, ?, ?, ?, ?, ?, ?, ?)`,
      [newUser.id, newUser.name, newUser.farm_name, newUser.email, newUser.password!, newUser.avatar!, newUser.created_at, 'PENDING_SYNC']
    );

    await dbEnqueueSyncItem(
      'user',
      newUser.id,
      'UPSERT',
      JSON.stringify({
        id: newUser.id,
        name: newUser.name,
        farm_name: newUser.farm_name,
        email: newUser.email,
        avatar: newUser.avatar,
        created_at: newUser.created_at
      })
    );

    return { success: true, user: newUser };
  } else {
    const exists = memoryStore.users.some((u) => u.email.toLowerCase() === normalizedEmail);
    if (exists) {
      return { success: false, message: 'Email sudah terdaftar.' };
    }
    const newUser: DBUser = {
      id: `USR-${Date.now()}`,
      name: name.trim(),
      farm_name: farmName.trim(),
      email: normalizedEmail,
      password: password.trim(),
      avatar,
      created_at: new Date().toISOString(),
      sync_status: 'PENDING_SYNC'
    };
    memoryStore.users.push(newUser);
    return { success: true, user: newUser };
  }
}

export async function dbLoginUser(
  email: string,
  password = ''
): Promise<{ success: boolean; user?: DBUser; message?: string }> {
  const db = await getDB();
  const normalizedEmail = email.trim().toLowerCase();

  if (db) {
    const user = await db.getFirstAsync<DBUser>(
      'SELECT * FROM users WHERE LOWER(email) = ?',
      [normalizedEmail]
    );
    if (!user) {
      return { success: false, message: 'Akun dengan email ini belum terdaftar. Silakan daftar baru.' };
    }
    if (password && user.password && user.password !== password.trim()) {
      return { success: false, message: 'Kata sandi salah. Silakan coba lagi.' };
    }
    return { success: true, user };
  } else {
    const user = memoryStore.users.find((u) => u.email.toLowerCase() === normalizedEmail);
    if (!user) {
      return { success: false, message: 'Akun belum terdaftar.' };
    }
    if (password && user.password && user.password !== password.trim()) {
      return { success: false, message: 'Kata sandi salah.' };
    }
    return { success: true, user };
  }
}

export async function dbUpdateUserProfile(
  id: string,
  name: string,
  farmName: string,
  avatar?: string
): Promise<boolean> {
  const db = await getDB();
  if (db) {
    await db.runAsync(
      `UPDATE users SET name = ?, farm_name = ?, avatar = COALESCE(?, avatar), sync_status = 'PENDING_SYNC' WHERE id = ?`,
      [name.trim(), farmName.trim(), avatar || null, id]
    );
    await dbEnqueueSyncItem(
      'user',
      id,
      'UPSERT',
      JSON.stringify({ id, name: name.trim(), farm_name: farmName.trim(), avatar })
    );
    return true;
  } else {
    const u = memoryStore.users.find((x) => x.id === id);
    if (u) {
      u.name = name.trim();
      u.farm_name = farmName.trim();
      if (avatar) u.avatar = avatar;
      u.sync_status = 'PENDING_SYNC';
      return true;
    }
    return false;
  }
}

export async function dbGetDefaultUser(): Promise<DBUser | null> {
  const db = await getDB();
  if (db) {
    return await db.getFirstAsync<DBUser>('SELECT * FROM users ORDER BY created_at ASC LIMIT 1');
  }
  return memoryStore.users[0] || null;
}

// ----------------- DIAGNOSIS HISTORY -----------------

export async function dbSaveDiagnosis(record: DBDiagnosisRecord): Promise<void> {
  const db = await getDB();
  const syncStatus: SyncStatus = record.sync_status || 'PENDING_SYNC';
  if (db) {
    await db.runAsync(
      `INSERT INTO diagnosis_history (id, user_id, date, time, disease_name, disease_id, percentage, symptoms_count, risk_level, cage_name, chicken_age, population_count, notes, created_timestamp, sync_status, synced_at, remote_id)
       VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)`,
      [
        record.id,
        record.user_id,
        record.date,
        record.time,
        record.disease_name,
        record.disease_id,
        record.percentage,
        record.symptoms_count,
        record.risk_level,
        record.cage_name || null,
        record.chicken_age ?? null,
        record.population_count ?? null,
        record.notes || null,
        record.created_timestamp,
        syncStatus,
        record.synced_at || null,
        record.remote_id || null
      ]
    );

    await dbEnqueueSyncItem(
      'diagnosis',
      record.id,
      'UPSERT',
      JSON.stringify({ ...record, sync_status: syncStatus })
    );
  } else {
    memoryStore.history.unshift({ ...record, sync_status: syncStatus });
    await dbEnqueueSyncItem(
      'diagnosis',
      record.id,
      'UPSERT',
      JSON.stringify({ ...record, sync_status: syncStatus })
    );
  }
}

export async function dbGetDiagnosisHistory(userId?: string): Promise<DBDiagnosisRecord[]> {
  const db = await getDB();
  if (db) {
    if (userId) {
      return await db.getAllAsync<DBDiagnosisRecord>(
        'SELECT * FROM diagnosis_history WHERE user_id = ? ORDER BY created_timestamp DESC',
        [userId]
      );
    }
    return await db.getAllAsync<DBDiagnosisRecord>(
      'SELECT * FROM diagnosis_history ORDER BY created_timestamp DESC'
    );
  }
  return userId ? memoryStore.history.filter((h) => h.user_id === userId) : memoryStore.history;
}

export async function dbDeleteSingleDiagnosis(id: string): Promise<void> {
  const db = await getDB();
  if (db) {
    await db.runAsync('DELETE FROM diagnosis_history WHERE id = ?', [id]);
    await db.runAsync('DELETE FROM sync_queue WHERE entity_id = ?', [id]);
    await dbEnqueueSyncItem('delete_diagnosis', id, 'DELETE', JSON.stringify({ id }));
  } else {
    memoryStore.history = memoryStore.history.filter((h) => h.id !== id);
  }
}

export async function dbClearDiagnosisHistory(userId?: string): Promise<void> {
  const db = await getDB();
  if (db) {
    if (userId) {
      await db.runAsync('DELETE FROM diagnosis_history WHERE user_id = ?', [userId]);
    } else {
      await db.runAsync('DELETE FROM diagnosis_history');
    }
  } else {
    if (userId) {
      memoryStore.history = memoryStore.history.filter((h) => h.user_id !== userId);
    } else {
      memoryStore.history = [];
    }
  }
}

// ----------------- SYNC QUEUE & BACKEND SYNCHRONIZATION -----------------

export async function dbEnqueueSyncItem(
  entityType: DBSyncQueueItem['entity_type'],
  entityId: string,
  action: DBSyncQueueItem['action'],
  payload: string
): Promise<void> {
  const now = Date.now();
  const id = `SYNC-${entityType}-${entityId}`;
  const db = await getDB();
  if (db) {
    await db.runAsync(
      `INSERT INTO sync_queue (id, entity_type, entity_id, action, payload, status, retry_count, last_error, created_at, updated_at)
       VALUES (?, ?, ?, ?, ?, 'PENDING', 0, NULL, ?, ?)
       ON CONFLICT(id) DO UPDATE SET
         action = excluded.action,
         payload = excluded.payload,
         status = 'PENDING',
         updated_at = excluded.updated_at`,
      [id, entityType, entityId, action, payload, now, now]
    );
  } else {
    const idx = memoryStore.syncQueue.findIndex((x) => x.id === id);
    const item: DBSyncQueueItem = {
      id,
      entity_type: entityType,
      entity_id: entityId,
      action,
      payload,
      status: 'PENDING',
      retry_count: 0,
      last_error: null,
      created_at: now,
      updated_at: now
    };
    if (idx >= 0) memoryStore.syncQueue[idx] = item;
    else memoryStore.syncQueue.push(item);
  }
}

export async function dbGetPendingSyncQueue(): Promise<DBSyncQueueItem[]> {
  const db = await getDB();
  if (db) {
    return await db.getAllAsync<DBSyncQueueItem>(
      "SELECT * FROM sync_queue WHERE status != 'SYNCED' ORDER BY created_at ASC"
    );
  }
  return memoryStore.syncQueue.filter((x) => x.status !== 'SYNCED');
}

export async function dbMarkItemSynced(
  queueId: string,
  entityType: DBSyncQueueItem['entity_type'],
  entityId: string,
  remoteId?: string
): Promise<void> {
  const nowIso = new Date().toISOString();
  const nowMs = Date.now();
  const db = await getDB();
  if (db) {
    await db.runAsync(
      "UPDATE sync_queue SET status = 'SYNCED', last_error = NULL, updated_at = ? WHERE id = ?",
      [nowMs, queueId]
    );
    if (entityType === 'diagnosis') {
      await db.runAsync(
        "UPDATE diagnosis_history SET sync_status = 'SYNCED', synced_at = ?, remote_id = COALESCE(?, remote_id) WHERE id = ?",
        [nowIso, remoteId || `SRV-${entityId}`, entityId]
      );
    } else if (entityType === 'user') {
      await db.runAsync(
        "UPDATE users SET sync_status = 'SYNCED', synced_at = ? WHERE id = ?",
        [nowIso, entityId]
      );
    }
  } else {
    const q = memoryStore.syncQueue.find((x) => x.id === queueId);
    if (q) {
      q.status = 'SYNCED';
      q.updated_at = nowMs;
    }
    if (entityType === 'diagnosis') {
      const h = memoryStore.history.find((x) => x.id === entityId);
      if (h) {
        h.sync_status = 'SYNCED';
        h.synced_at = nowIso;
        h.remote_id = remoteId || `SRV-${entityId}`;
      }
    } else if (entityType === 'user') {
      const u = memoryStore.users.find((x) => x.id === entityId);
      if (u) {
        u.sync_status = 'SYNCED';
        u.synced_at = nowIso;
      }
    }
  }
}

export async function dbMarkItemSyncFailed(
  queueId: string,
  entityType: DBSyncQueueItem['entity_type'],
  entityId: string,
  errorMsg: string
): Promise<void> {
  const nowMs = Date.now();
  const db = await getDB();
  if (db) {
    await db.runAsync(
      "UPDATE sync_queue SET status = 'FAILED', retry_count = retry_count + 1, last_error = ?, updated_at = ? WHERE id = ?",
      [errorMsg, nowMs, queueId]
    );
    if (entityType === 'diagnosis') {
      await db.runAsync(
        "UPDATE diagnosis_history SET sync_status = 'SYNC_FAILED' WHERE id = ?",
        [entityId]
      );
    }
  } else {
    const q = memoryStore.syncQueue.find((x) => x.id === queueId);
    if (q) {
      q.status = 'FAILED';
      q.retry_count += 1;
      q.last_error = errorMsg;
      q.updated_at = nowMs;
    }
    if (entityType === 'diagnosis') {
      const h = memoryStore.history.find((x) => x.id === entityId);
      if (h) h.sync_status = 'SYNC_FAILED';
    }
  }
}

export async function dbEnsureUnsyncedEnqueued(userId?: string): Promise<number> {
  const records = await dbGetDiagnosisHistory(userId);
  let count = 0;
  for (const r of records) {
    if (r.sync_status !== 'SYNCED') {
      await dbEnqueueSyncItem('diagnosis', r.id, 'UPSERT', JSON.stringify(r));
      count++;
    }
  }
  return count;
}

// ----------------- NOTIFICATIONS -----------------

export async function dbAddNotification(
  userId: string,
  title: string,
  message: string,
  type = 'diagnosis'
): Promise<DBNotification> {
  const now = new Date();
  const notif: DBNotification = {
    id: `NOTIF-${Date.now()}`,
    user_id: userId,
    title,
    message,
    date: now.toLocaleDateString('id-ID', { day: 'numeric', month: 'short', year: 'numeric' }),
    time: now.toLocaleTimeString('id-ID', { hour: '2-digit', minute: '2-digit' }),
    is_read: 0,
    type,
    created_timestamp: now.getTime()
  };

  const db = await getDB();
  if (db) {
    await db.runAsync(
      `INSERT INTO notifications (id, user_id, title, message, date, time, is_read, type, created_timestamp)
       VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?)`,
      [notif.id, notif.user_id, notif.title, notif.message, notif.date, notif.time, notif.is_read, notif.type, notif.created_timestamp]
    );
  } else {
    memoryStore.notifications.unshift(notif);
  }
  return notif;
}

export async function dbGetNotifications(userId?: string): Promise<DBNotification[]> {
  const db = await getDB();
  if (db) {
    if (userId) {
      return await db.getAllAsync<DBNotification>(
        'SELECT * FROM notifications WHERE user_id = ? ORDER BY created_timestamp DESC',
        [userId]
      );
    }
    return await db.getAllAsync<DBNotification>(
      'SELECT * FROM notifications ORDER BY created_timestamp DESC'
    );
  }
  return userId ? memoryStore.notifications.filter((n) => n.user_id === userId) : memoryStore.notifications;
}

export async function dbMarkNotificationsRead(userId?: string): Promise<void> {
  const db = await getDB();
  if (db) {
    if (userId) {
      await db.runAsync('UPDATE notifications SET is_read = 1 WHERE user_id = ?', [userId]);
    } else {
      await db.runAsync('UPDATE notifications SET is_read = 1');
    }
  } else {
    memoryStore.notifications.forEach((n) => {
      if (!userId || n.user_id === userId) n.is_read = 1;
    });
  }
}

export async function dbClearNotifications(userId?: string): Promise<void> {
  const db = await getDB();
  if (db) {
    if (userId) {
      await db.runAsync('DELETE FROM notifications WHERE user_id = ?', [userId]);
    } else {
      await db.runAsync('DELETE FROM notifications');
    }
  } else {
    if (userId) {
      memoryStore.notifications = memoryStore.notifications.filter((n) => n.user_id !== userId);
    } else {
      memoryStore.notifications = [];
    }
  }
}
