-- Сбрасываем старые таблицы, если вы запускаете скрипт повторно
DROP TABLE IF EXISTS audit_log, writeoffs, marking_codes, batch_items, batches, departments, products, suppliers CASCADE;

-- 1. Поставщики (suppliers)
CREATE TABLE suppliers (
    supplier_id BIGINT GENERATED ALWAYS AS IDENTITY PRIMARY KEY,
    inn VARCHAR(12) NOT NULL UNIQUE,
    name VARCHAR(255) NOT NULL,
    address VARCHAR(255)
);

-- 2. Препараты (products)
CREATE TABLE products (
    product_id BIGINT GENERATED ALWAYS AS IDENTITY PRIMARY KEY,
    gtin VARCHAR(14) NOT NULL UNIQUE,
    trade_name VARCHAR(255) NOT NULL,
    inn_name VARCHAR(255),
    dosage_form VARCHAR(100)
);

-- 3. Отделения больницы (departments)
CREATE TABLE departments (
    department_id BIGINT GENERATED ALWAYS AS IDENTITY PRIMARY KEY,
    name VARCHAR(150) NOT NULL UNIQUE,
    head_nurse VARCHAR(150)
);

-- 4. Партии поставок (batches)
CREATE TABLE batches (
    batch_id BIGINT GENERATED ALWAYS AS IDENTITY PRIMARY KEY,
    supplier_id BIGINT NOT NULL,
    invoice_number VARCHAR(50) NOT NULL UNIQUE,
    delivery_date TIMESTAMP NOT NULL DEFAULT CURRENT_TIMESTAMP,
    status VARCHAR(30) NOT NULL CHECK (status IN ('pending', 'accepted', 'rejected')),
    CONSTRAINT fk_batches_supplier FOREIGN KEY (supplier_id)
        REFERENCES suppliers (supplier_id)
        ON DELETE CASCADE ON UPDATE RESTRICT
);

-- 5. Позиции в партии (batch_items — связь M:N между batches и products)
CREATE TABLE batch_items (
    batch_item_id BIGINT GENERATED ALWAYS AS IDENTITY PRIMARY KEY,
    batch_id BIGINT NOT NULL,
    product_id BIGINT NOT NULL,
    quantity INT NOT NULL CHECK (quantity > 0),
    series VARCHAR(50) NOT NULL,
    expiration_date TIMESTAMP NOT NULL,
    CONSTRAINT fk_items_batch FOREIGN KEY (batch_id)
        REFERENCES batches (batch_id)
        ON DELETE CASCADE ON UPDATE RESTRICT,
    CONSTRAINT fk_items_product FOREIGN KEY (product_id)
        REFERENCES products (product_id)
        ON DELETE CASCADE ON UPDATE RESTRICT
);

-- 6. Коды маркировки DataMatrix (marking_codes)
CREATE TABLE marking_codes (
    code_id BIGINT GENERATED ALWAYS AS IDENTITY PRIMARY KEY,
    batch_item_id BIGINT NOT NULL,
    datamatrix_code VARCHAR(150) NOT NULL UNIQUE,
    cis_status VARCHAR(30) NOT NULL CHECK (cis_status IN ('verified', 'invalid', 'written_off')),
    verified_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    CONSTRAINT fk_codes_batch_item FOREIGN KEY (batch_item_id)
        REFERENCES batch_items (batch_item_id)
        ON DELETE CASCADE ON UPDATE RESTRICT
);

-- 7. Списания в отделения (writeoffs)
CREATE TABLE writeoffs (
    writeoff_id BIGINT GENERATED ALWAYS AS IDENTITY PRIMARY KEY,
    code_id BIGINT NOT NULL UNIQUE,
    department_id BIGINT NOT NULL,
    reason VARCHAR(255) NOT NULL,
    writeoff_date TIMESTAMP NOT NULL DEFAULT CURRENT_TIMESTAMP,
    CONSTRAINT fk_writeoffs_code FOREIGN KEY (code_id)
        REFERENCES marking_codes (code_id)
        ON DELETE CASCADE ON UPDATE RESTRICT,
    CONSTRAINT fk_writeoffs_department FOREIGN KEY (department_id)
        REFERENCES departments (department_id)
        ON DELETE CASCADE ON UPDATE RESTRICT
);

-- 8. Таблица аудита по 152-ФЗ (audit_log)
CREATE TABLE audit_log (
    log_id BIGINT GENERATED ALWAYS AS IDENTITY PRIMARY KEY,
    user_id BIGINT,
    new_value JSONB,
    old_value JSONB,
    "timestamp" TIMESTAMP NOT NULL DEFAULT CURRENT_TIMESTAMP,
    CONSTRAINT fk_audit_department FOREIGN KEY (user_id)
        REFERENCES departments (department_id)
        ON DELETE SET NULL ON UPDATE RESTRICT
);

-- Индексы для частого поиска
CREATE INDEX idx_products_gtin ON products (gtin);
CREATE INDEX idx_marking_codes_dm ON marking_codes (datamatrix_code);
CREATE INDEX idx_batches_supplier ON batches (supplier_id);
CREATE INDEX idx_batch_items_batch ON batch_items (batch_id);
CREATE INDEX idx_writeoffs_department ON writeoffs (department_id);
