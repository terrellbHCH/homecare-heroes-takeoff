import os

class Settings:
    UPLOAD_DIR = os.getenv("UPLOAD_DIR", "./uploads")
    EXPORT_DIR = os.getenv("EXPORT_DIR", "./exports")
    CORS_ORIGINS = os.getenv("CORS_ORIGINS", "*").split(",")
    COMPANY_NAME = os.getenv("COMPANY_NAME", "Homecare Heroes")
    PRIMARY_COLOR = os.getenv("PRIMARY_COLOR", "#0b2a49")  # deep navy-ish
    ACCENT_COLOR = os.getenv("ACCENT_COLOR", "#d4a017")    # gold-ish

settings = Settings()
