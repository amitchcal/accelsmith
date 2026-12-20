AccelSmith site: upload steps (Hostinger)
1. hPanel > Websites > accelsmith.com > File Manager > public_html. Back up anything already there.
2. Upload this zip into public_html and extract it, so index.html sits directly in public_html.
3. Create the mailbox info@accelsmith.com (hPanel > Emails). The audit form mails to it through contact.php.
4. Test: open /free-ai-audit.html, submit a test, check the inbox and the spam folder.
5. Insights: add articles to insights/articles.json as {"title":"","date":"","summary":"","url":""}. An empty list shows "Coming soon".
6. Do not change DNS records for mail.
Placeholders to complete before going live are in privacy.html and terms.html (text in [brackets]).
