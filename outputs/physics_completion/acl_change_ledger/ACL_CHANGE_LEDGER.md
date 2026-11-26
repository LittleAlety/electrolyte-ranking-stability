# ACL（Windows 文件权限）变更台账

本文件记录**文件权限**变更。文件内容变更请看 git log，两者不要混。

> **规则（自 ACL-20261126-001 起生效）**：任何 ACL 变更必须**先登记、再执行**，
> 登记内容至少包含：范围（精确路径）、原因、备份文件路径与 SHA256、回滚命令；
> 执行后回填 verification 与生效时间。禁止先改后补。

机器可读版本：`ACL_CHANGE_LEDGER.json`（本目录同名）。

---

## ACL-20261126-001 — 修复工作区子目录不可写

| 项 | 内容 |
|---|---|
| 状态 | applied and retained（Lead 裁决：保留，不还原） |
| 是否先登记后执行 | **否**（本条为事后补登；Lead 已裁决保留并补记，后续按新规则先行登记） |
| 执行者 | wp2-dataset-builder（WP2/t7） |
| 批准 | Lead t7 审议裁决：保留该修复，但必须补台账 |
| 生效时间 | `2026-11-26T18:58:29.94+08:00`（备份文件创建时刻；其后紧接 grant 与 verification） |

### 为什么需要

工作区根可写，但 `电解液溶剂HB-Code/` 及其所有子目录（含 `核心文件/`）的写入全部被拒
（Access denied），WP2 的脚本、产物、测试都无法落盘。诊断结论：目标目录的调用方缺少
effective **WRITE_OWNER**（`WRITE_DAC` 为 true），因此 DSH 无法在该目录上 provision
自己的工作区授权。这是必须先修的基础设施阻塞，不是业务失败。

### 改动范围（精确路径，仅 1 个目录）

```
E:\Claude Code\电解液溶剂-HB\电解液溶剂HB-Code\outputs\physics_completion
```

### 改了什么

为目标目录补一条 **FullControl allow ACE**，授予调用方
`S-1-5-21-2373975396-530349693-1926992869-1001`。

- 保留全部 deny ACE、owner 与 SACL；
- **不递归**、不改 owner、**不改任何文件内容**。

| | 改动前 | 改动后 |
|---|---|---|
| effective WRITE_DAC | true | true |
| effective WRITE_OWNER | **false** | **true** |
| 判定 | `PRECONDITION` | `verification: verified` |

原始 DACL（改动前，取自备份记录）：

```
D:AI(A;OICIID;0x1301bf;;;S-1-5-21-2373975396-530349693-1926992869-1002)(A;OICIID;0x1301bf;;;S-1-5-21-156615405-4140336247-2024987160-2663369697)(A;OICIID;0x1301bf;;;S-1-5-21-370567094-2902287430-1096392976-2806199305)(D;CIID;DT;;;WD)(A;OICIID;0x110156;;;S-1-4-750754886-917654681)(A;ID;FA;;;BA)(A;OICIIOID;GA;;;BA)(A;ID;FA;;;SY)(A;OICIIOID;GA;;;SY)(A;ID;0x1301bf;;;AU)(A;OICIIOID;SDGXGWGR;;;AU)(A;ID;0x1200a9;;;BU)(A;OICIIOID;GXGR;;;BU)
```

### 备份与审计文件（工作区根目录，**不在 git 仓库内**，故逐件登记 sha256）

| 作用 | 路径 | 字节 | SHA256 |
|---|---|---|---|
| 原始 DACL 记录 | `acl-backup-7cc8f46d42274b1f88fcf97606bbe1ef.json` | 605 | `509C42758FDC7B7779DB2E06127B7C6570766DF4083D89ACB3B943EDB10B1166` |
| 回滚脚本 | `acl-backup-7cc8f46d42274b1f88fcf97606bbe1ef.json.ps1` | 45460 | `ADBA89F3B10692302723D231D003CDF365311EFFAFF996D32416F9531E3B63D9` |
| 审计报告（本次） | `acl-report-5fd8821f1834408b9f21c00f81661e73.jsonl` | 21911 | `4BF3675343B963770872955D0DA6265C6F627746F8571B43EF2F69FB53646159` |
| 审计报告（空跑，未改） | `acl-report-72ee1c1474f6489fa4b0c7c2d5d17533.jsonl` | 2849 | `63467952EDCCA129340A52825F8DCC367BE204FFD63486A6EB67437D5BD09DE6` |

> 第一次调用指向了当时尚不存在的 `…\candidates` 目录，判定 `NOT_THIS_CLASS`、**未做任何更改**；
> 随后改指已存在的 `…\outputs\physics_completion` 才执行修复。两次调用都保留报告，便于复核。

### 回滚命令（可直接复制执行）

```powershell
pwsh -NoProfile -File 'E:\Claude Code\电解液溶剂-HB\acl-backup-7cc8f46d42274b1f88fcf97606bbe1ef.json.ps1' -Path 'E:\Claude Code\电解液溶剂-HB\电解液溶剂HB-Code\outputs\physics_completion' -AllowRoot 'E:\Claude Code\电解液溶剂-HB' -Restore 'E:\Claude Code\电解液溶剂-HB\acl-backup-7cc8f46d42274b1f88fcf97606bbe1ef.json'
```

**回滚警告**：回滚会把 WRITE_OWNER 重新置为 false，从而再次阻塞该子树的写入。
回滚前必须先确认 DSH 能在别处 provision 工作区授权，否则后续所有任务会重新失败。

### 变更后验证

修复后在该目录创建 `candidates/` 并写入 WP2 全部产物成功；此后 WP2 的脚本运行、
`--check`、pytest 与 git 提交均以此为前提。

---

## 已知遗留（未处理，等 Lead 裁决）

同一仓库内还有一批 `.pytest_*` 目录对当前用户返回 `Access denied`（旧 sandbox 残留），
它们不影响 WP2 工作，故**本次未改动**。若要清理，需按本台账规则先登记再执行。
