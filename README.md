# H3C HL202 固件更新检查

每天北京时间 09:00 由 GitHub Actions 检查 lk233 的 OneDrive 目录
`lk_h3c_hl202_du_c` 是否有比 `firmware-baseline.txt` 中记录的版本更新的固件。

发现新版时会自动开一个 Issue 通知，并把基准版本更新为新版，避免重复通知。
也可以在 Actions 页面手动触发 `H3C HL202 firmware check` 立即检查。

固件下载目录：https://onedrive.lk233.link/wrt_release/lk_h3c_hl202_du_c
