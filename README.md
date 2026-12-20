# robot-ainur

Repositori praktikum Version Control & CI/CD untuk Robotika.

## Struktur
- `hardware/` skematik, BOM
- `firmware/` low level control
- `ros2_ws/src/` mid & high level control
- `docker/`, `docs/`, `.github/workflows/`

## Menjalankan test
    pip install pytest
    cd ros2_ws/src/robot_control && pytest
- Anti-windup: integral dijepit saat keluaran jenuh
