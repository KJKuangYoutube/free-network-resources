# 贡献指南 (Contributing)

欢迎提交新的公开免费资源、失效报告和配置修复。

## 提交前

1. **不要提交任何私人信息**：私人机场订阅链接、WireGuard 私钥、token、账号密码都不要进 PR/Issue。`config.yaml` 已被 `.gitignore` 忽略，不要绕过。
2. 新增服务商请写清：官网、免费额度、协议、核查日期；没实测的标注「未实测」，不要写绝对化宣称（如「最干净」「100% 直连」）。
3. 改 `profiles/kjkuang.conf` 时必须同步改 `profiles/shadowrocket.conf`，两份保持字节一致（`diff` 无输出）。
4. 改生成脚本或模板后先本地验证：

   ```bash
   pip install pyyaml
   python3 scripts/generate_clash.py
   python3 -m unittest discover -s scripts -p 'test_*.py'
   ```

5. 生成物 `dist/clash.yaml` 不要含占位私钥；WARP/Proton 默认关闭，模板里只留占位符。

## 失效报告

开 Issue 写明：哪个服务商/链接、什么时间、什么现象（打不开/无节点/额度变化）。
不要贴你自己的订阅链接或账号信息。
