CREATE TABLE IF NOT EXISTS patients (
    id          BIGINT      GENERATED ALWAYS AS IDENTITY PRIMARY KEY,
    mrn         TEXT        NOT NULL UNIQUE,
    name        TEXT        NOT NULL,
    gender      CHAR(1)     NOT NULL,
    birth_date  DATE        NOT NULL,
    height_cm   NUMERIC(5, 2),
    weight_kg   NUMERIC(5, 2),
    created_at  TIMESTAMPTZ NOT NULL DEFAULT NOW(),
    updated_at  TIMESTAMPTZ NOT NULL DEFAULT NOW(),
    CONSTRAINT patients_gender_chk CHECK (gender IN ('M', 'F', 'O'))
);

COMMENT ON TABLE  patients             IS '환자 마스터 정보';
COMMENT ON COLUMN patients.id          IS '환자 PK (자동 증가)';
COMMENT ON COLUMN patients.mrn         IS '환자 등록번호 (Medical Record Number)';
COMMENT ON COLUMN patients.name        IS '환자 이름';
COMMENT ON COLUMN patients.gender      IS '성별 (M: 남, F: 여, O: 기타)';
COMMENT ON COLUMN patients.birth_date  IS '생년월일';
COMMENT ON COLUMN patients.height_cm   IS '신장 (cm)';
COMMENT ON COLUMN patients.weight_kg   IS '체중 (kg)';
COMMENT ON COLUMN patients.created_at  IS '레코드 생성 시각';
COMMENT ON COLUMN patients.updated_at  IS '레코드 최종 수정 시각';

CREATE OR REPLACE FUNCTION set_updated_at()
RETURNS TRIGGER AS $$
BEGIN
    NEW.updated_at = NOW();
    RETURN NEW;
END;
$$ LANGUAGE plpgsql;

CREATE TRIGGER patients_set_updated_at
    BEFORE UPDATE ON patients
    FOR EACH ROW
    EXECUTE FUNCTION set_updated_at();