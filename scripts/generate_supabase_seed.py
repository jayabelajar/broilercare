r"""Generate Supabase SQL schema (with RLS) and seed data + JSON store from knowledgeBase.ts."""

import json
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
BACKEND = ROOT.parent / "backend" if (ROOT.parent / "backend").exists() else ROOT / "backend"
SUPABASE_DIR = BACKEND / "supabase"
DATA_DIR = BACKEND / "data"
SUPABASE_DIR.mkdir(parents=True, exist_ok=True)
DATA_DIR.mkdir(parents=True, exist_ok=True)

kb_text = (ROOT / "src" / "data" / "knowledgeBase.ts").read_text(encoding="utf-8")

diseases = []
for m in re.finditer(
    r"id:\s*'([^']+)',\s*code:\s*'([^']+)',\s*name:\s*'((?:\\'|[^'])+)',\s*latinName:\s*'((?:\\'|[^'])+)',\s*riskLevel:\s*'([^']+)',\s*description:\s*'([^']+)',\s*causes:\s*'([^']+)',\s*prevention:\s*'([^']+)',\s*treatment:\s*'([^']+)',\s*sourceReference:\s*'([^']+)'",
    kb_text,
):
    did, code, name, latin, risk, desc, causes, prev, treat, sref = m.groups()
    diseases.append({
        "id": did,
        "code": code,
        "name": name.replace("\\'", "'"),
        "latin_name": latin.replace("\\'", "'"),
        "risk_level": risk,
        "description": desc,
        "causes": causes,
        "prevention": prev,
        "treatment": treat,
        "source_reference": sref,
    })

symptoms = []
for m in re.finditer(
    r"\{\s*id:\s*'([^']+)',\s*code:\s*'([^']+)',\s*name:\s*'([^']+)',\s*category:\s*'([^']+)',\s*description:\s*'([^']+)',\s*sourceReference:\s*'([^']+)'\s*\}",
    kb_text,
):
    sid, code, name, cat, desc, sref = m.groups()
    symptoms.append({
        "id": sid,
        "code": code,
        "name": name,
        "category": cat,
        "description": desc,
        "source_reference": sref,
    })

rules = []
for m in re.finditer(
    r"\{\s*id:\s*'([^']+)',\s*diseaseId:\s*'([^']+)',\s*symptomId:\s*'([^']+)',\s*mb:\s*([0-9.]+),\s*md:\s*([0-9.]+),\s*cfExpert:\s*([0-9.]+),\s*sourceReference:\s*'([^']+)',\s*validationStatus:\s*'([^']+)'\s*\}",
    kb_text,
):
    rid, did, sid, mb, md, cf, sref, vstat = m.groups()
    rules.append({
        "id": rid,
        "disease_id": did,
        "symptom_id": sid,
        "mb": float(mb),
        "md": float(md),
        "cf_expert": float(cf),
        "source_reference": sref,
        "validation_status": vstat,
    })

users = [
    {
        "id": "USR-SEED-01",
        "name": "Budi Santoso",
        "farm_name": "Berkah Broiler Farm",
        "email": "peternak@broilercare.id",
        "role": "peternak",
        "avatar": "👨‍🌾",
        "created_at": "2026-11-08T11:30:00.000Z",
    },
    {
        "id": "ADM-01",
        "name": "Drh. Rani Vet & Admin",
        "farm_name": "Politeknik Negeri Jember / Validator",
        "email": "admin@broilercare.id",
        "role": "admin",
        "avatar": "🩺",
        "created_at": "2026-11-08T10:00:00.000Z",
    },
]

diagnosis_history = [
    {
        "id": "HIST-INIT-1",
        "user_id": "USR-SEED-01",
        "date": "8 Nov 2026",
        "time": "18:30",
        "disease_id": "P13",
        "disease_name": "CRD (Chronic Respiratory Disease)",
        "percentage": 99,
        "symptoms_count": 5,
        "risk_level": "SEDANG",
        "cage_name": "Kandang 1 - Postal",
        "chicken_age": 24,
        "population_count": 5000,
        "notes": "Ayam tampak lesu dan ngorok di malam hari saat suhu dingin",
        "created_timestamp": 1794137400000,
        "synced_at": "2026-11-24T12:00:00.000Z",
    }
]

seed_store = {
    "kb_version": "1.0.0",
    "updated_at": "2026-11-30T10:30:00.000Z",
    "diseases": diseases,
    "symptoms": symptoms,
    "diagnostic_rules": rules,
    "users": users,
    "diagnosis_history": diagnosis_history,
}

(DATA_DIR / "seed.json").write_text(json.dumps(seed_store, indent=2, ensure_ascii=False), encoding="utf-8")


def sql_str(val):
    if val is None:
        return "NULL"
    return "'" + str(val).replace("'", "''") + "'"


sql_lines = [
    "-- ============================================================================",
    "-- BROILERCARE EXPERT SYSTEM — SUPABASE POSTGRESQL SCHEMA & INITIAL SEED DATA",
    "-- Project URL: https://cmysyjubtdosxapychqc.supabase.co",
    "-- Jalankan script SQL ini di Supabase Dashboard -> SQL Editor -> New Query",
    "-- ============================================================================",
    "",
    "-- 1. TABEL DISEASES (13 Penyakit Ayam Broiler)",
    "CREATE TABLE IF NOT EXISTS public.diseases (",
    "  id TEXT PRIMARY KEY,",
    "  code TEXT UNIQUE NOT NULL,",
    "  name TEXT NOT NULL,",
    "  latin_name TEXT NOT NULL,",
    "  risk_level TEXT NOT NULL DEFAULT 'SEDANG',",
    "  description TEXT NOT NULL,",
    "  causes TEXT NOT NULL,",
    "  prevention TEXT NOT NULL,",
    "  treatment TEXT NOT NULL,",
    "  source_reference TEXT NOT NULL DEFAULT 'Agustin et al. (2024)',",
    "  updated_at TIMESTAMPTZ NOT NULL DEFAULT NOW()",
    ");",
    "",
    "-- 2. TABEL SYMPTOMS (35 Gejala Klinis Unik Terkategori)",
    "CREATE TABLE IF NOT EXISTS public.symptoms (",
    "  id TEXT PRIMARY KEY,",
    "  code TEXT UNIQUE NOT NULL,",
    "  name TEXT NOT NULL,",
    "  category TEXT NOT NULL,",
    "  description TEXT,",
    "  source_reference TEXT NOT NULL DEFAULT 'Tabel 3',",
    "  updated_at TIMESTAMPTZ NOT NULL DEFAULT NOW()",
    ");",
    "",
    "-- 3. TABEL DIAGNOSTIC_RULES (59 Relasi Gejala-Penyakit & Bobot Certainty Factor)",
    "CREATE TABLE IF NOT EXISTS public.diagnostic_rules (",
    "  id TEXT PRIMARY KEY,",
    "  disease_id TEXT NOT NULL REFERENCES public.diseases(id) ON DELETE CASCADE,",
    "  symptom_id TEXT NOT NULL REFERENCES public.symptoms(id) ON DELETE CASCADE,",
    "  mb NUMERIC(5,4) NOT NULL DEFAULT 0.0,",
    "  md NUMERIC(5,4) NOT NULL DEFAULT 0.0,",
    "  cf_expert NUMERIC(5,4) NOT NULL DEFAULT 0.0,",
    "  source_reference TEXT NOT NULL DEFAULT 'Tabel 4',",
    "  validation_status TEXT NOT NULL DEFAULT 'SOURCE_VERIFIED',",
    "  updated_at TIMESTAMPTZ NOT NULL DEFAULT NOW()",
    ");",
    "",
    "-- 4. TABEL USERS (Peternak & Admin / Dokter Hewan Validator)",
    "CREATE TABLE IF NOT EXISTS public.users (",
    "  id TEXT PRIMARY KEY,",
    "  name TEXT NOT NULL,",
    "  farm_name TEXT NOT NULL,",
    "  email TEXT UNIQUE NOT NULL,",
    "  role TEXT NOT NULL DEFAULT 'peternak',",
    "  avatar TEXT DEFAULT '👨‍🌾',",
    "  created_at TIMESTAMPTZ NOT NULL DEFAULT NOW(),",
    "  updated_at TIMESTAMPTZ NOT NULL DEFAULT NOW()",
    ");",
    "",
    "-- 5. TABEL DIAGNOSIS_HISTORY (Riwayat Konsultasi Tersinkron dari Aplikasi Mobile)",
    "CREATE TABLE IF NOT EXISTS public.diagnosis_history (",
    "  id TEXT PRIMARY KEY,",
    "  user_id TEXT NOT NULL,",
    "  date TEXT NOT NULL,",
    "  time TEXT NOT NULL,",
    "  disease_id TEXT NOT NULL,",
    "  disease_name TEXT NOT NULL,",
    "  percentage NUMERIC(5,2) NOT NULL,",
    "  symptoms_count INTEGER NOT NULL DEFAULT 0,",
    "  risk_level TEXT NOT NULL DEFAULT 'SEDANG',",
    "  cage_name TEXT,",
    "  chicken_age INTEGER,",
    "  population_count INTEGER,",
    "  notes TEXT,",
    "  created_timestamp BIGINT NOT NULL,",
    "  synced_at TIMESTAMPTZ NOT NULL DEFAULT NOW()",
    ");",
    "",
    "-- 6. AKTIFKAN ROW LEVEL SECURITY (RLS) & POLICY AKSES API",
    "ALTER TABLE public.diseases ENABLE ROW LEVEL SECURITY;",
    "ALTER TABLE public.symptoms ENABLE ROW LEVEL SECURITY;",
    "ALTER TABLE public.diagnostic_rules ENABLE ROW LEVEL SECURITY;",
    "ALTER TABLE public.users ENABLE ROW LEVEL SECURITY;",
    "ALTER TABLE public.diagnosis_history ENABLE ROW LEVEL SECURITY;",
    "",
    "DROP POLICY IF EXISTS \"Allow public full access on diseases\" ON public.diseases;",
    "CREATE POLICY \"Allow public full access on diseases\" ON public.diseases FOR ALL USING (true) WITH CHECK (true);",
    "",
    "DROP POLICY IF EXISTS \"Allow public full access on symptoms\" ON public.symptoms;",
    "CREATE POLICY \"Allow public full access on symptoms\" ON public.symptoms FOR ALL USING (true) WITH CHECK (true);",
    "",
    "DROP POLICY IF EXISTS \"Allow public full access on diagnostic_rules\" ON public.diagnostic_rules;",
    "CREATE POLICY \"Allow public full access on diagnostic_rules\" ON public.diagnostic_rules FOR ALL USING (true) WITH CHECK (true);",
    "",
    "DROP POLICY IF EXISTS \"Allow public full access on users\" ON public.users;",
    "CREATE POLICY \"Allow public full access on users\" ON public.users FOR ALL USING (true) WITH CHECK (true);",
    "",
    "DROP POLICY IF EXISTS \"Allow public full access on diagnosis_history\" ON public.diagnosis_history;",
    "CREATE POLICY \"Allow public full access on diagnosis_history\" ON public.diagnosis_history FOR ALL USING (true) WITH CHECK (true);",
    "",
    "-- 7. SEED DATA: 13 PENYAKIT AYAM BROILER",
]

for d in diseases:
    sql_lines.append(
        f"INSERT INTO public.diseases (id, code, name, latin_name, risk_level, description, causes, prevention, treatment, source_reference) "
        f"VALUES ({sql_str(d['id'])}, {sql_str(d['code'])}, {sql_str(d['name'])}, {sql_str(d['latin_name'])}, {sql_str(d['risk_level'])}, "
        f"{sql_str(d['description'])}, {sql_str(d['causes'])}, {sql_str(d['prevention'])}, {sql_str(d['treatment'])}, {sql_str(d['source_reference'])}) "
        f"ON CONFLICT (id) DO UPDATE SET name = EXCLUDED.name, latin_name = EXCLUDED.latin_name, risk_level = EXCLUDED.risk_level, "
        f"description = EXCLUDED.description, causes = EXCLUDED.causes, prevention = EXCLUDED.prevention, treatment = EXCLUDED.treatment;"
    )

sql_lines.append("\n-- 8. SEED DATA: 35 GEJALA KLINIS UNIK")
for s in symptoms:
    sql_lines.append(
        f"INSERT INTO public.symptoms (id, code, name, category, description, source_reference) "
        f"VALUES ({sql_str(s['id'])}, {sql_str(s['code'])}, {sql_str(s['name'])}, {sql_str(s['category'])}, {sql_str(s['description'])}, {sql_str(s['source_reference'])}) "
        f"ON CONFLICT (id) DO UPDATE SET name = EXCLUDED.name, category = EXCLUDED.category, description = EXCLUDED.description;"
    )

sql_lines.append("\n-- 9. SEED DATA: 59 ATURAN RELASI & BOBOT CERTAINTY FACTOR")
for r in rules:
    sql_lines.append(
        f"INSERT INTO public.diagnostic_rules (id, disease_id, symptom_id, mb, md, cf_expert, source_reference, validation_status) "
        f"VALUES ({sql_str(r['id'])}, {sql_str(r['disease_id'])}, {sql_str(r['symptom_id'])}, {r['mb']}, {r['md']}, {r['cf_expert']}, "
        f"{sql_str(r['source_reference'])}, {sql_str(r['validation_status'])}) "
        f"ON CONFLICT (id) DO UPDATE SET mb = EXCLUDED.mb, md = EXCLUDED.md, cf_expert = EXCLUDED.cf_expert, validation_status = EXCLUDED.validation_status;"
    )

sql_lines.append("\n-- 10. SEED DATA: USERS & SAMPLE DIAGNOSIS HISTORY")
for u in users:
    sql_lines.append(
        f"INSERT INTO public.users (id, name, farm_name, email, role, avatar) "
        f"VALUES ({sql_str(u['id'])}, {sql_str(u['name'])}, {sql_str(u['farm_name'])}, {sql_str(u['email'])}, {sql_str(u['role'])}, {sql_str(u['avatar'])}) "
        f"ON CONFLICT (id) DO UPDATE SET name = EXCLUDED.name, farm_name = EXCLUDED.farm_name, role = EXCLUDED.role;"
    )

for h in diagnosis_history:
    sql_lines.append(
        f"INSERT INTO public.diagnosis_history (id, user_id, date, time, disease_id, disease_name, percentage, symptoms_count, risk_level, cage_name, chicken_age, population_count, notes, created_timestamp) "
        f"VALUES ({sql_str(h['id'])}, {sql_str(h['user_id'])}, {sql_str(h['date'])}, {sql_str(h['time'])}, {sql_str(h['disease_id'])}, "
        f"{sql_str(h['disease_name'])}, {h['percentage']}, {h['symptoms_count']}, {sql_str(h['risk_level'])}, {sql_str(h['cage_name'])}, "
        f"{h['chicken_age']}, {h['population_count']}, {sql_str(h['notes'])}, {h['created_timestamp']}) "
        f"ON CONFLICT (id) DO NOTHING;"
    )

(SUPABASE_DIR / "schema.sql").write_text("\n".join(sql_lines), encoding="utf-8")
print(f"Generated {SUPABASE_DIR / 'schema.sql'} and {DATA_DIR / 'seed.json'}")
print(f"Counts: {len(diseases)} diseases, {len(symptoms)} symptoms, {len(rules)} rules")
