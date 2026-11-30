class Database {
     
    private readonly instance: Database | null = null;
    
    private connected: bool = false;
    private queryCount: number = 0;

    private constructor() {
        console.log("Database instance created");
    }

    public static getInstance() {

        if(Database.instance == null) {
            Database.instance = new Database();
        }

        return Database.instance;
    }
    
    public connect() {
        if(this.connected) {
            console.log('Already connected, reusing connection');
            return;
        }
        
        this.connected = true;
        console.log('Connected to database');
    }

    public query(queryString:str) {

        if(!this.connected) {
            console.log('Not connected. Call connect() first.');
            return;
        }

        this.queryCount++;

        console.log(`Query #${this.queryCount}: ${queryString}`);

    }
}

// test
let instance1 = Database.getInstance();
let instance2 = Database.getInstance();

instance1.connect();
instance2.query("SELECT * FROM `users`")
instance1.connect();