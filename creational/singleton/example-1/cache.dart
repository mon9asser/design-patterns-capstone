class Cache {
    
    static Cache? instance;
    static bool allowed = false;

    Cache() {
        if( !Cache.allowed ) {
            throw StateError("This calling is not allowed use Cache.getInstance()");
        }
    }

    static getInstance() {
        if (Cache.instance == null ) {
            Cache.allowed = true;
            try {
                Cache.instance = Cache();
            } finally {
                Cache.allowed = false;
            }
        }

        return Cache.instance;
    }

    

}

// Test
void main(){
    try {
        var c1 = Cache.getInstance();
        var c2 = Cache.getInstance();
        print(c1 == c2);

    } catch(e){
        print(e);
    }
}