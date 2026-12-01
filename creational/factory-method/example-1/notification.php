<?php 

interface NotificationSender {
    public function send(string $message): string;
}

class EmailSender implements NotificationSender {
    public function send(string $message): string {
        return "[Email] Sending notification: {$message}";
    }
}

class SMSSender implements NotificationSender {
    public function send(string $message): string {
        return "[SMS] Sending notification: {$message}";
    }
}

class WhatsAppSender implements NotificationSender {
    public function send(string $message): string {
        return "[WhatsApp] Sending notification: {$message}";
    }
}


abstract class NotificationCreator {
    
    public abstract function createSender(): NotificationSender;
    
    public function notify(string $message): string {
        $object = $this->createSender();
        return $object->send($message);
    }

}


class EmailNotificationCreator extends NotificationCreator {
    public function createSender(): NotificationSender {
        return new EmailSender();
    }
}

class SMSNotificationCreator extends NotificationCreator {
    public function createSender(): NotificationSender {
        return new SMSSender();
    }
}

class WhatsAppNotificationCreator extends NotificationCreator {
    public function createSender(): NotificationSender {
        return new WhatsAppSender();
    }    
}

  
$creators = [
    new EmailNotificationCreator(),
    new SMSNotificationCreator(),
    new WhatsAppNotificationCreator()
];

$message = "Your order has been shipped.";

foreach ($creators as $creator) {
    echo $creator->notify($message) . PHP_EOL;
}