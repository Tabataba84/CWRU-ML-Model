from sqlalchemy import create_engine
import urllib.parse

def get_engine():
    """make MySQL connection """
    config = {
        'user': 'root',         
        'password': 'At.12345678',          
        'host': 'localhost',
        'database': 'cwru'
    }
    
    password_encoded = urllib.parse.quote_plus(config['password'])
    connection_string = f"mysql+pymysql://{config['user']}:{password_encoded}@{config['host']}/{config['database']}"
    
    return create_engine(connection_string, pool_pre_ping=True)

def get_connection():
    engine = get_engine()
    return engine.connect()