<?php 

class Logger {

    private $logs = [];
    private static $instance = null;
    
    private function __construct() {}

    public static function getInstance() {
        if( Logger::$instance == null ) {
            Logger::$instance = new Logger();
        }

        return Logger::$instance;
    }

    public function log(string $message) {
        $timestamp = date("Y-m-d H:i:s");
        array_push($this->logs, "[{$timestamp}]" . ' ' . $message);
    }
    
    public function getLogs(): array {
        return $this->logs;
    }
}

// Test
$instance = Logger::getInstance();
$instance->log("this is a new logs");
$logs = $instance->getLogs();
print_r($logs);