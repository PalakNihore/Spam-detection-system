spam-call-detection/
│
├── api/
│   └── app.py
│
├── models/
│   ├── spam_model.pkl
│   └── train_model.py
│
├── features/
│   └── feature_engineering.py
│
├── services/
│   └── spam_detector.py
│
├── database/
│   └── db.py
│
├── schemas/
│   └── call_schema.py
│
├── utils/
│   └── config.py
│
├── data/
│   └── sample_call_data.csv
│
├── requirements.txt
│
├── Dockerfile
│
└── README.md


COMMANDS: 
-- For runing the Code 
python -m uvicorn api.app:app

