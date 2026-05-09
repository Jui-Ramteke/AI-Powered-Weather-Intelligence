from sqlalchemy import create_engine, Column, Integer, String, Float, DateTime
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.orm import sessionmaker
import datetime

Base = declarative_base()

# Define the Alert Log Table
class AlertLog(Base):
    __tablename__ = 'alert_logs'
    id = Column(Integer, primary_key=True)
    city = Column(String)
    alert_type = Column(String)
    severity = Column(String)
    timestamp = Column(DateTime, default=datetime.datetime.utcnow)

# Define Search History Table
class SearchHistory(Base):
    __tablename__ = 'search_history'
    id = Column(Integer, primary_key=True)
    city = Column(String)
    temp = Column(Float)
    timestamp = Column(DateTime, default=datetime.datetime.utcnow)

# Database Setup
engine = create_engine('sqlite:///data/weather_data.db')
Session = sessionmaker(bind=engine)
Base.metadata.create_all(engine)

def log_alert(city, alert_type, severity):
    session = Session()
    new_alert = AlertLog(city=city, alert_type=alert_type, severity=severity)
    session.add(new_alert)
    session.commit()
    session.close()

def log_search(city, temp):
    session = Session()
    new_search = SearchHistory(city=city, temp=temp)
    session.add(new_search)
    session.commit()
    session.close()