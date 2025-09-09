# Public -> Accessible everywhere (self.data)
# Protected -> Prefix _ , intended for child classes
# Private -> Prefix __ , hidden from outside

class SecureETL:
    def __init__(self,db_name):
        self.db_name = db_name
        self._connection = None
        self.__password = "secret123"
    def _connect(self): #Protected
        self._connection = f"Connected to {self.db_name}"
        print("[CONNECT] Using password hidden")
    
    def __load(self):   #Private
        print(f"[LOAD] wriiten to DB securely with {self.__password}")
    
    def run(self):
        self._connect()
        self.__load()


