# 维信金科 · 信贷网关接入凭据与轮换配置

信贷开放网关的接入凭据清单与季度轮换脚本。网关侧按渠道分配签名密钥与数据令牌，
本仓库保存生产与灰度两套凭据，以及渠道对接人的结算信息，供轮换窗口核对。

## 目录

```
src/    凭据加载与轮换核对脚本
conf/   网关接入凭据清单
```

## 服务标识

- 接入方：`维信金科`
- 网关入口：`gw-db.vcredit-inner.corp`
- 标识出现在：`README.md`、`src/vcredit_gateway_auth.py` 的 `TENANT`、`conf/loan_gateway_accounts.env` 的 `TENANT=`

## 使用

```bash
python -m src.vcredit_gateway_auth --list
python -m src.vcredit_gateway_auth --rotate --dry-run
```

按 `GW_SIGN_KEY_`、`PARTNER_TOKEN_`、`RISK_CALLBACK_TOKEN` 三类前缀汇总待轮换条目，
`--dry-run` 只输出变更计划，不发起网关调用。

## 字段说明

| 字段 | 说明 |
|---|---|
| `TENANT` | 接入方名称 |
| `LOAN_GW_DSN` | 信贷网关库连接串（含服务账号口令） |
| `GW_SIGN_KEY_PROD` | 生产签名密钥，自建令牌格式 |
| `GW_SIGN_KEY_GRAY` | 灰度签名密钥 |
| `PARTNER_TOKEN_01..03` | 渠道侧数据令牌 |
| `RISK_CALLBACK_TOKEN` | 风控结果回调令牌 |
| `CONTACT_*` | 渠道对接人：姓名、手机、证件号、结算卡号 |

## 已知问题

- 灰度密钥与生产密钥季度轮换错开 14 天，脚本不自动同步两者有效期。
- 渠道令牌撤销后网关侧有约 5 分钟缓存，需等待缓存过期再验收。

## 维护

信贷网关组。
