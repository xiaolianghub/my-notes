

### 第一步：创建 systemd service 文件



粘贴以下内容（已根据你的路径 `/etc/singbox` 调整）：

```ini
cat > /etc/systemd/system/sing-box.service << 'EOF'
[Unit]
Description=sing-box service
Documentation=https://sing-box.sagernet.org
After=network.target network-online.target nss-lookup.target
Wants=network-online.target

[Service]
Type=simple
WorkingDirectory=/etc/sing-box
ExecStartPre=/bin/sleep 5
ExecStart=/etc/sing-box/sing-box run -c /etc/sing-box/config.json
Restart=on-failure
RestartSec=10s
LimitNOFILE=infinity
CapabilityBoundingSet=CAP_NET_ADMIN CAP_NET_BIND_SERVICE CAP_NET_RAW CAP_SYS_PTRACE
AmbientCapabilities=CAP_NET_ADMIN CAP_NET_BIND_SERVICE CAP_NET_RAW CAP_SYS_PTRACE

[Install]
WantedBy=multi-user.target
EOF
```

保存退出（`Ctrl+O` → `Enter` → `Ctrl+X`）。

### 第二步：确认内核有执行权限

bash

```bash
chmod +x /etc/singbox/sing-box
```

------

### 第三步：加载并启用服务

bash

```bash
# 重载 systemd 配置
systemctl daemon-reload

# 设置开机自启 + 立即启动
systemctl enable --now sing-box
```

------

### 第四步：验证状态

bash

```bash
systemctl status sing-box
```

------

### 日常管理命令（来自官方文档） [sagernet](https://sing-box.sagernet.org/installation/package-manager/)

| 操作     | 命令                                     |
| -------- | ---------------------------------------- |
| 启动     | `systemctl start sing-box`               |
| 停止     | `systemctl stop sing-box`                |
| 重启     | `systemctl restart sing-box`             |
| 开机自启 | `systemctl enable sing-box`              |
| 取消自启 | `systemctl disable sing-box`             |
| 查看日志 | `journalctl -u sing-box --output cat -e` |
| 实时日志 | `journalctl -u sing-box --output cat -f` |

**几点说明：**

- `CapabilityBoundingSet` / `AmbientCapabilities` 是官方 service 文件的标准配置，让 sing-box 无需完整 root 权限也能操作网络（TUN、TProxy、绑定低端口等）。
- `Restart=on-failure` 确保崩溃后自动重启。
- 如果你的配置用到了 TUN 模式，`CAP_NET_ADMIN` 是必须的；仅做代理入站可以按需精简。



------



### Debian 开启 IP 转发

#### 临时开启（重启失效）

bash

```bash
sysctl -w net.ipv4.ip_forward=1
# IPv6 同理
sysctl -w net.ipv6.conf.all.forwarding=1
```

------

#### 永久开启（推荐）

编辑配置文件：

bash

```bash
nano /etc/sysctl.conf
```

找到或添加以下行（去掉注释 `#`）：

```
net.ipv4.ip_forward=1
net.ipv6.conf.all.forwarding=1
```

保存后立即生效：

bash

```bash
sysctl -p
```

------

#### 验证是否生效

bash

```bash
sysctl net.ipv4.ip_forward
# 输出 net.ipv4.ip_forward = 1 即为成功
```

------

**说明：** sing-box 的 TUN 模式或透明代理（TProxy）都依赖 IP 转发，建议同时开启 IPv4 和 IPv6。

------



### Mihomo systemctl 管理命令

| 操作               | 命令                             |
| ------------------ | -------------------------------- |
| 启动               | `systemctl start mihomo`         |
| 停止               | `systemctl stop mihomo`          |
| 重启               | `systemctl restart mihomo`       |
| 重载配置（不断连） | `systemctl reload mihomo`        |
| 查看运行状态       | `systemctl status mihomo`        |
| 开机自启           | `systemctl enable mihomo`        |
| 取消开机自启       | `systemctl disable mihomo`       |
| 立即启动并开机自启 | `systemctl enable --now mihomo`  |
| 立即停止并取消自启 | `systemctl disable --now mihomo` |
| 查看日志           | `journalctl -u mihomo -e`        |
| 实时日志           | `journalctl -u mihomo -f`        |
| 查看最近100行日志  | `journalctl -u mihomo -n 100`    |
| 重载 systemd 配置  | `systemctl daemon-reload`        |

> 修改了 `.service` 文件后需要先执行 `daemon-reload`，再 `restart` 才能生效。





------

docker run -d --name sing-box-subscribe -p 5000:5000 hestudy/sing-box-subscribe  后端 singbox

------

ping 百度 ping -c 4 www.baidu.com    测试网页服务访问  curl -I https://www.baidu.com

ping 谷歌 ping -c 4 www.google.com   测试网页服务访问  curl -I https://www.google.com

测试是否能否联网 阿里DNS ping -c 4 223.5.5.5   谷歌DNS  ping -c 4 8.8.8.8

一 条命令快速检查 正常可以返回公网ip   curl -4 -s https://ip.sb

------

docker run -it -d \
--restart=always \
-e SUB_STORE_FRONTEND_BACKEND_PATH=/T3B9dgzBzdRbBF8Aqx7P \
-p 3001:3001 \
-v /etc/sub-store:/opt/app/data \
--name sub-store \
xream/sub-store



   访问地址 http://192.168.31.176.:3001?api=http://192.168.31.176:3001/T3B9dgzBzdRbBF8Aqx7P

------

查看已经安装的包

```bash
apt list --installed
```

过滤搜索：

```bash
apt list --installed | grep 关键词
```

或者

```bash
dpkg -l
```

加过滤：

```bash
dpkg -l | grep 关键词
```

------

sudo apt purge 包名      # 第一步：删除指定包+其配置文件
sudo apt autoremove      # 第二步：清理因此变成孤立的依赖包

------

直链服务器脚本

bash -c "$(curl -fsSL https://getindex.netlify.app/init.sh)"

------

#### 方法一：使用 `nftables` 开启 NAT（最推荐，Issue 中最多人成功）

如果你的 Debian 12 / Ubuntu 系统使用的是 `nftables`（现代 Linux 的默认网络防火墙工具），请在终端中依次运行以下命令：

1. **查看你的主网卡名称：** 运行 `ip link` 或 `ifconfig`，找到连接上级路由/互联网的网卡名字（例如 `ens3`、`eth0` 或 `enp3s0`）。

2. **添加 nftables 规则（将下方的 `ens3` 替换为你实际的网卡名）：**

   Bash

   ```
   sudo nft add table nat
   sudo nft add chain nat postrouting { type nat hook postrouting priority 100 \; }
   sudo nft add rule nat postrouting oifname "ens33" masquerade
   ```

参考链接 https://github.com/daeuniverse/dae/issues/340

------

持久化 nftables 规则主要有以下几种方法，按常见程度排列：

**方法一：保存到 /etc/nftables.conf，并启用 nftables 服务（推荐，适用于 Debian/Ubuntu）**

1. 先确认规则已经在内核里生效（你已经做过了），然后把当前规则导出到配置文件：

bash

```bash
sudo sh -c "nft list ruleset > /etc/nftables.conf"
```

1. 确保该配置文件会在开机时被加载，检查 `/etc/nftables.conf` 开头一般会有：

```
#!/usr/sbin/nft -f
```

如果没有，手动加上这一行在文件最开头。

1. 启用并设置开机自启：

bash

```bash
sudo systemctl enable nftables
sudo systemctl start nftables
```

之后系统重启会自动执行 `/etc/nftables.conf` 里的规则。

**方法二：在 /etc/nftables.conf 里手写规则（更可控，便于版本管理）**

不直接用 `nft list ruleset` 整体导出，而是手动编辑该文件，比如：

bash

```bash
sudo nano /etc/nftables.conf
```

写入：

```
#!/usr/sbin/nft -f

table nat {
    chain postrouting {
        type nat hook postrouting priority 100;
        oifname "ens33" masquerade
    }
}
```



sudo nft -c -f /etc/nftables.conf   # -c 是 check，只检查语法不实际执行保存后同样执行：

bash

```bash
sudo systemctl enable nftables
sudo systemctl restart nftables
```

这种方式的好处是配置文件内容清晰，不会因为系统里其他临时规则被一起导出进去

**验证是否生效**

改完之后建议重启一次系统，再用以下命令确认规则还在：

bash

```bash
sudo nft list ruleset
```

如果重启后规则还存在，说明持久化成功。

------

DNS的ipv6会拒绝  DNS配置添加到第二排

qtype(aaaa) -> reject

