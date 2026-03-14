<?php
libxml_disable_entity_loader(true);
$xmlfile = file_get_contents('php://input');
$dom = new DOMDocument();
$dom->loadXML($xmlfile, LIBXML_NOWARNING);
$contact = simplexml_import_dom($dom);
$name = htmlspecialchars($contact->name);
$email = htmlspecialchars($contact->email);
$subject = htmlspecialchars($contact->subject);
$message = htmlspecialchars($contact->message);

echo "Thanks for the message, $name !";
?>
