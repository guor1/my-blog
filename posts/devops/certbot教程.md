以下是 Certbot 的完整使用文档，从配置 Nginx 开始，涵盖证书申请、安装到自动续期的全流程。

---

## 一、准备工作

### 1.1 前提条件

在使用 Certbot 之前，请确保满足以下条件：

- **已注册的域名**，且 DNS 的 A 记录已正确解析到服务器公网 IP
- **服务器 80 端口对外开放**（Let's Encrypt 的 HTTP-01 验证需要）
- **Nginx 已安装并运行**

### 1.2 安装 Certbot 及 Nginx 插件

**Ubuntu/Debian 系统**：
```bash
sudo apt update
sudo apt install certbot python3-certbot-nginx
```

**CentOS/RHEL 系统**：
```bash
sudo yum install -y epel-release
sudo yum install -y certbot python2-certbot-nginx
```

**Arch Linux 系统**：
```bash
sudo pacman -S certbot certbot-nginx
```

**通用方式（Snap）**：
```bash
sudo snap install --classic certbot
```

---

## 二、配置 Nginx（纯净的 80 端口配置）

**这是最关键的一步**：Certbot 的 `--nginx` 插件要求 Nginx 配置文件在初始状态下是“干净”且语法正确的。如果配置中已经包含 `listen 443 ssl` 但证书文件尚不存在，Nginx 将无法通过配置测试，Certbot 也会报错。

### 2.1 创建纯净的 Nginx 配置

编辑你的站点配置文件（例如 `/etc/nginx/sites-available/bear3.fun` 或 `/etc/nginx/conf.d/your-domain.conf`）：

```nginx
server {
    listen 80;
    server_name your-domain.com;  # 替换为你的域名

    location / {
        # 你的代理配置或其他内容
        proxy_pass http://127.0.0.1:18789/;  # 示例：代理到本地服务
        proxy_set_header Host $host;
        proxy_set_header X-Real-IP $remote_addr;
        proxy_set_header X-Forwarded-For $proxy_add_x_forwarded_for;
        proxy_redirect off;
    }
}
```

**关键点**：
- **只监听 80 端口**，不要包含任何 `listen 443 ssl` 或 `ssl_certificate` 指令
- 确保配置语法正确

### 2.2 启用配置并测试

```bash
# 如果使用 sites-available/sites-enabled 模式，创建软链接
sudo ln -s /etc/nginx/sites-available/your-domain.com /etc/nginx/sites-enabled/

# 测试配置语法
sudo nginx -t

# 重载 Nginx
sudo systemctl reload nginx
```

此时访问 `http://your-domain.com` 应该能正常看到你的站点内容。

---

## 三、获取并安装 SSL 证书

### 3.1 使用 --nginx 插件（自动配置）

这是**最推荐**的方式，Certbot 会自动检测 Nginx 配置、获取证书、并自动修改配置文件启用 HTTPS：

```bash
sudo certbot --nginx -d your-domain.com -d www.your-domain.com
```

**执行过程**：
1. Certbot 会提示输入邮箱地址（用于证书过期提醒）
2. 同意 Let's Encrypt 服务条款
3. 选择是否将 HTTP 流量自动重定向到 HTTPS（建议选 `2`）

**执行后**，Certbot 会自动：
- 获取证书并保存到 `/etc/letsencrypt/live/your-domain.com/`
- 修改 Nginx 配置文件，添加 `listen 443 ssl` 及证书路径
- 重载 Nginx 使 HTTPS 生效

### 3.2 仅获取证书（手动配置）

如果你希望手动控制 Nginx 配置，可以使用 `certonly` 模式：

```bash
# webroot 模式（推荐，不影响现有 Nginx 服务）
sudo certbot certonly --webroot -w /var/www/html -d your-domain.com

# standalone 模式（需要临时停止 Nginx）
sudo certbot certonly --standalone -d your-domain.com
```

获取证书后，手动编辑 Nginx 配置添加 HTTPS 支持：

```nginx
server {
    listen 443 ssl http2;
    listen [::]:443 ssl http2;
    server_name your-domain.com;

    ssl_certificate /etc/letsencrypt/live/your-domain.com/fullchain.pem;
    ssl_certificate_key /etc/letsencrypt/live/your-domain.com/privkey.pem;
    include /etc/letsencrypt/options-ssl-nginx.conf;

    # 你的其他配置...
}

# HTTP 重定向到 HTTPS（可选）
server {
    listen 80;
    server_name your-domain.com;
    return 301 https://$host$request_uri;
}
```

### 3.3 多域名证书

一张证书可以覆盖多个域名（SAN 证书）：
```bash
sudo certbot --nginx -d example.com -d www.example.com -d mail.example.com
```

---

## 四、验证证书

### 4.1 浏览器验证

访问 `https://your-domain.com`，浏览器地址栏应显示锁图标。

### 4.2 命令行验证

```bash
# 查看所有证书信息
sudo certbot certificates

# 检查证书到期时间
echo | openssl s_client -servername your-domain.com -connect your-domain.com:443 2>/dev/null | openssl x509 -noout -dates
```

---

## 五、配置自动续期

Let's Encrypt 证书有效期为 **90 天**，必须配置自动续期。

### 5.1 方式 A：systemd timer（推荐）

适用于 Ubuntu 16.04+、CentOS 7+、Debian 8+ 等使用 systemd 的系统：

```bash
# 查看 timer 状态
sudo systemctl status certbot.timer

# 启用并启动 timer（如果未启用）
sudo systemctl enable --now certbot.timer

# 查看 timer 执行日志
sudo journalctl -u certbot.service
```

### 5.2 方式 B：Cron 定时任务

```bash
sudo crontab -e
# 添加以下行（每天凌晨 2 点检查并续期）
0 2 * * * /usr/bin/certbot renew --quiet --post-hook "systemctl reload nginx"
```

查看已配置的定时任务：
```bash
sudo crontab -l | grep certbot
```

### 5.3 测试续期

```bash
# 模拟续期（不会真正更新证书）
sudo certbot renew --dry-run

# 如果输出 "The dry run was successful"，说明续期流程正常
```

### 5.4 续期后钩子（post-hook）

如果证书更新后需要执行额外操作（如重启服务），可以配置：

```bash
# 方式一：在 cron 中指定
0 2 * * * /usr/bin/certbot renew --quiet --post-hook "systemctl reload nginx"

# 方式二：在 /etc/letsencrypt/renewal-hooks/post/ 目录下放置脚本
sudo mkdir -p /etc/letsencrypt/renewal-hooks/post/
sudo nano /etc/letsencrypt/renewal-hooks/post/reload-nginx.sh
# 内容：
#!/bin/bash
systemctl reload nginx
sudo chmod +x /etc/letsencrypt/renewal-hooks/post/reload-nginx.sh
```

---

## 六、常见问题与故障排查

### 6.1 配置测试失败：`no "ssl_certificate" is defined`

**错误信息**：
```
[emerg] no "ssl_certificate" is defined for the "listen ... ssl" directive
```

**原因**：Nginx 配置中已有 `listen 443 ssl` 但未指定证书路径，或证书文件尚不存在。

**解决方案**：按照第二章所述，将配置文件还原为仅监听 80 端口的“纯净”状态，再运行 Certbot。

### 6.2 验证失败：`Invalid response from ... 404`

**原因**：Certbot 无法通过 `http://your-domain.com/.well-known/acme-challenge/` 路径完成域名验证。

**解决方案**：
1. 确认域名 DNS 解析正确
2. 确认 80 端口可从公网访问
3. 检查 Nginx 配置是否拦截了 `/.well-known/` 路径

如需手动放行验证路径：
```nginx
location ^~ /.well-known/acme-challenge/ {
    root /var/www/html;
}
```

### 6.3 证书续期失败

查看详细日志：
```bash
sudo tail -f /var/log/letsencrypt/renewal.log
sudo tail -f /var/log/letsencrypt/letsencrypt.log
```

### 6.4 防火墙与安全组

确保证书申请和续期所需的端口已开放：
- **TCP 80**（HTTP-01 验证必需）
- **TCP 443**（HTTPS 服务）

### 6.5 扩展已有证书添加新域名

```bash
sudo certbot --nginx --expand -d existing-domain.com -d new-domain.com
```

### 6.6 查看证书到期时间

```bash
sudo certbot certificates
```

---

## 七、配置示例汇总

### 最终 Nginx 配置（Certbot 自动修改后）

```nginx
# HTTP → HTTPS 重定向（由 Certbot 管理）
server {
    if ($host = your-domain.com) {
        return 301 https://$host$request_uri;
    }
    listen 80;
    server_name your-domain.com;
    return 404;
}

# HTTPS 服务（由 Certbot 管理）
server {
    server_name your-domain.com;
    listen 443 ssl;
    ssl_certificate /etc/letsencrypt/live/your-domain.com/fullchain.pem;
    ssl_certificate_key /etc/letsencrypt/live/your-domain.com/privkey.pem;
    include /etc/letsencrypt/options-ssl-nginx.conf;
    ssl_dhparam /etc/letsencrypt/ssl-dhparams.pem;

    location / {
        proxy_pass http://127.0.0.1:18789/;
        proxy_set_header Host $host;
        proxy_set_header X-Real-IP $remote_addr;
        proxy_set_header X-Forwarded-For $proxy_add_x_forwarded_for;
        proxy_redirect off;
    }
}
```

---

## 八、快速命令参考

| 操作 | 命令 |
|------|------|
| 安装 Certbot | `sudo apt install certbot python3-certbot-nginx` |
| 获取并安装证书 | `sudo certbot --nginx -d your-domain.com` |
| 仅获取证书 | `sudo certbot certonly --webroot -w /var/www/html -d your-domain.com` |
| 查看证书信息 | `sudo certbot certificates` |
| 测试续期 | `sudo certbot renew --dry-run` |
| 手动续期 | `sudo certbot renew` |
| 查看日志 | `sudo tail -f /var/log/letsencrypt/letsencrypt.log` |
| 测试 Nginx 配置 | `sudo nginx -t` |
| 重载 Nginx | `sudo systemctl reload nginx` |

---

> **提示**：Certbot 官方提供了针对不同操作系统和 Web 服务器的详细安装指南，可访问 [certbot.eff.org](https://certbot.eff.org/) 获取最新信息。