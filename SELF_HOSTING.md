# 自建分支

本 fork 保留执念版的自动回复、自动发货和多账号实现，部署由私有 `yhx-deploy` 仓库统一管理。不要直接运行上游在线安装脚本或用浮动 `latest` 覆盖自建版本。上游许可证及声明保留。

## 本分支的部署差异

- 新数据库首次创建 `admin` 时必须注入至少 16 位的 `BOOTSTRAP_ADMIN_PASSWORD`；不再创建公开的默认密码，也不打印密码。已有用户不会被重置。
- 连接池允许按小规模自建配置，X1 使用数据库 20/20/10 和 Redis 50，避免被强制限制为至少 600。
- Dockerfile 接受 `PYTHON_IMAGE`、`NODE_IMAGE`、`NGINX_IMAGE` 构建参数，由部署仓库固定基础镜像摘要；默认 Python 3.11 Bookworm、Node 22 和 Nginx stable。

- `MYSQL_SSL_CA` 为同步、异步及线程内数据库入口统一启用 TLS，验证 CA 和服务名；X1 为 `mysql` 签发专用证书。
- Python 镜像先安装依赖与浏览器，再复制业务源码；业务代码更新不重复下载浏览器。

- 页面沿用已有系统字体栈，移除未使用且会阻塞首屏的 Google Fonts 样式表；此项参考 Modern Web Guidance 的加载性能建议。

## 发布入口

编排、基础镜像版本、私有环境模板、数据卷、检查和回滚说明位于 `yhx-deploy/vps/yhx-ubuntu-X1-frp/apps/xianyu/`。该目录固定本仓库的完整提交 SHA，在 X1 从源码构建四个服务；MySQL/Redis 使用独立实例，不共享其他业务数据。

自建实例只开放 LAN/Tailscale，关闭公开注册与远程广告/公告，不配置外部 Token、密码登录或滑块服务；默认使用本地 Web Token 和本地浏览器模式。真实闲鱼账号、自动发货策略和交易验收另行配置。
