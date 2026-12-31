# AeroTwin: PINN for turbine blade heat conduction

| Folder | Contents |
|---|---|
| backend | 2D PINN, 3D PINN (forward and inverse), DeepXDE cross-check |
| frontend | React dashboard: 3D heatmap and time slider |
| synthetic_dataset | Mock sensor data |
| reports | Mid review and final report |

## Run
    pip install -r requirements.txt
    python backend/heat2d_pinn.py
    python backend/train.py
    python backend/train.py --inverse
    DDE_BACKEND=pytorch python backend/deepxde_check.py
    python -m http.server -d frontend

## Limitations
Simplified blade, dimensionless values, mock data, no Navier-Stokes or CFD benchmark.
