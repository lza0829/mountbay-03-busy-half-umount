# -*- coding: utf-8 -*-
"""水位政策一：「卸成才算成」失败码。

政策语义：忙点检查与改已卸必须同成败，任一失败整票回滚到
“已挂且占用仍在”的点卸载前水位。

本文件只放该政策的失败码，与「先清占用」政策失败码分文件存放。
"""
from __future__ import annotations

# 前置：挂载已不是已挂（无票可开）
E_NOT_MOUNTED = "uat.success_only.not_mounted"
# 忙点检查发现占用中：同成败票直接判失败并回滚
E_BUSY_BLOCK = "uat.success_only.busy_block"
# 同票清忙步骤失败
E_CLEAR_BUSY = "uat.success_only.clear_busy_failed"
# 同票改已卸步骤失败
E_MARK_UMOUNTED = "uat.success_only.mark_unmounted_failed"
# 并发占忙在忙点检查之后插入，打断卸载（半截失败闭样本）
E_CONCURRENT_BUSY = "uat.success_only.concurrent_busy_interrupt"
# 挂载已被另一张票锁走（并发卸载互斥）
E_TICKET_LOCKED = "uat.success_only.ticket_locked"

# 失败码 -> 中文说明
码说明 = {
    E_NOT_MOUNTED: "挂载非已挂，不能开卸载票",
    E_BUSY_BLOCK: "忙点占用中，卸成才算成票判失败，整票回滚",
    E_CLEAR_BUSY: "同票清忙失败，整票回滚到点卸前水位",
    E_MARK_UMOUNTED: "同票改已卸失败，整票回滚到点卸前水位",
    E_CONCURRENT_BUSY: "并发再占忙打断卸载，整票回滚到点卸前水位",
    E_TICKET_LOCKED: "该挂载已有卸载票在途，拒绝并发卸载",
}
