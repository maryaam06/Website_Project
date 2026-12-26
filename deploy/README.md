# Putting it on a server

For a fresh Ubuntu 24.04 server and a domain name that points to it. Replace
`YOUR_DOMAIN` and `YOUR_REPO_URL`. Run these on the server as a user with `sudo`.

**1. Updates and firewall.** Allow SSH before turning the firewall on, or you will lock yourself out.

```bash
sudo apt update && sudo apt upgrade -y
sudo apt install -y python3-venv git nginx sqlite3 certbot python3-certbot-nginx ufw unattended-upgrades
sudo ufw allow OpenSSH && sudo ufw allow 'Nginx Full' && sudo ufw enable
sudo dpkg-reconfigure -plow unattended-upgrades
```

**2. The app.** It runs as its own user, which has no login and can't edit the code.

```bash
sudo useradd --system --shell /usr/sbin/nologin simulator
sudo git clone YOUR_REPO_URL /opt/simulator
sudo python3 -m venv /opt/simulator/.venv
sudo /opt/simulator/.venv/bin/pip install -r /opt/simulator/requirements.txt
```

**3. Settings.** The secret key stays on the server and never goes in GitHub.

```bash
printf 'SECRET_KEY=%s\nDATABASE=/var/lib/simulator/simulator.db\nHTTPS_ONLY=1\n' "$(openssl rand -hex 32)" | sudo tee /etc/simulator.env > /dev/null
sudo chmod 600 /etc/simulator.env
```

**4. Start it, now and after every reboot.**

```bash
sudo cp /opt/simulator/deploy/simulator.service /etc/systemd/system/
sudo systemctl daemon-reload && sudo systemctl enable --now simulator
```

**5. Web server and HTTPS.** Games only work over HTTPS with these settings, so don't skip certbot.

```bash
sudo cp /opt/simulator/deploy/nginx.conf /etc/nginx/sites-available/simulator
sudo sed -i 's/YOUR_DOMAIN/your.real.domain/' /etc/nginx/sites-available/simulator
sudo ln -s /etc/nginx/sites-available/simulator /etc/nginx/sites-enabled/
sudo nginx -t && sudo systemctl reload nginx
sudo certbot --nginx -d YOUR_DOMAIN
```

**6. Daily backups at 03:00.** These stay on the same server, so download a copy now and then too.

```bash
echo '0 3 * * * root /opt/simulator/deploy/backup.sh' | sudo tee /etc/cron.d/simulator-backup
sudo /opt/simulator/deploy/backup.sh && sudo ls -l /var/backups/simulator
```

**Clear your own test answers before sharing the link**

```bash
sudo sqlite3 /var/lib/simulator/simulator.db "DELETE FROM answers;"
```

**If something breaks**, read the log:

```bash
sudo journalctl -u simulator -n 50
```
