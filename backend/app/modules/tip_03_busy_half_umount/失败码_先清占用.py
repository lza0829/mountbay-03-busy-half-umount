# -*- coding: utf-8 -*-
"""水位政策二：「先清占用再允许改已卸」失败码。

政策语义：清忙失败不得改已卸；清忙成功与改已卸仍须同成败，
任一失败整票回到点卸载前水位。

本文件只放该政策的失败码，与「卸成才算成」政策失败码分文件存放。
"""
from __future__ import annotations

# 前置：挂载已不是已挂（无票可开）
E_NOT_MOUNTED = "uat.clear_first.not_mounted"
# 先清占用阶段失败：禁止进入改已卸步骤
E_CLEAR_BUSY = "uat.clear_first.clear_busy_failed"
# 清忙成功后改已卸失败：同成败回滚，忙点须恢复为占用
E_MARK_UMOUNTED = "uat.clear_first.mark_unmounted_failed"
# 并发再占忙在清忙后、改已卸前插入
E_CONCURRENT_BUSY = "uat.clear_first.concurrent_busy_interrupt"
# 挂载已被另一张票锁走（并发卸载互斥）
E_TICKET_LOCKED = "uat.clear_first.ticket_locked"

# 失败码 -> 中文说明
码说明 = {
    E_NOT_MOUNTED: "挂载非已挂，不能开卸载票",
    E_CLEAR_BUSY: "先清占用失败，不得改已卸，整票回滚",
    E_MARK_UMOUNTED: "清忙后改已卸失败，同成败回滚并恢复占用",
    E_CONCURRENT_BUSY: "清忙后并发再占忙，整票回滚并恢复占用",
    E_TICKET_LOCKED: "该挂载已有卸载票在途，拒绝并发卸载",
}
