<?php
// Free AI audit handler for Hostinger: validates the form and emails info@accelsmith.com.
header('Content-Type: application/json; charset=utf-8');
const TO = 'info@accelsmith.com';
function out($code, $arr) { http_response_code($code); echo json_encode($arr); exit; }
if ($_SERVER['REQUEST_METHOD'] !== 'POST') out(405, ['error' => 'Method not allowed.']);
$d = json_decode(file_get_contents('php://input'), true) ?: [];
if (!empty($d['website'])) out(201, ['message' => 'Thank you. Your request has been received.']); // honeypot
$one = function ($k, $max) use ($d) { return trim(substr(str_replace(["\r", "\n"], ' ', (string)($d[$k] ?? '')), 0, $max)); };
$multi = function ($k, $max) use ($d) { return trim(substr((string)($d[$k] ?? ''), 0, $max)); };
$name = $one('name', 100); $email = $one('email', 180); $phone = $one('phone', 40);
$company = $one('company', 160); $size = $one('size', 60); $industry = $one('industry', 120); $country = $one('country', 80);
$sens = $one('sensitivity', 80); $when = $one('timeline', 60);
$p1 = $multi('process1', 1500); $p2 = $multi('process2', 1500); $p3 = $multi('process3', 1500); $tools = $multi('tools', 1500);
if ($name === '') out(400, ['error' => 'Please enter your name.']);
if (!filter_var($email, FILTER_VALIDATE_EMAIL)) out(400, ['error' => 'Please enter a valid email address.']);
if ($company === '' || $p1 === '' || $tools === '') out(400, ['error' => 'Please complete the required fields.']);
$body = "Free AI audit request\n\n"
  . "Company: $company\nSize: $size\nIndustry: $industry\nCountry: $country\n\n"
  . "Top 3 time-consuming processes\n1) $p1\n2) $p2\n3) $p3\n\n"
  . "Tools used today: $tools\nData sensitivity: $sens\nTimeline: $when\n\n"
  . "Contact: $name\nEmail: $email\nPhone: $phone\n";
$headers = "From: AccelSmith Website <" . TO . ">\r\nReply-To: $email\r\nContent-Type: text/plain; charset=utf-8";
$ok = mail(TO, '=?UTF-8?B?' . base64_encode("Free AI audit request: $company") . '?=', $body, $headers);
if (!$ok) out(500, ['error' => 'Your request could not be sent. Please email info@accelsmith.com.']);
out(201, ['message' => 'Thank you. We have received your request and will reply to your email.']);
