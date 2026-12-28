# MTAI Skill Registry

MTAI 画布的公开文本技能目录。画布读取 [dist/skills.json](dist/skills.json)，默认每 24 小时检查更新，也可在技能广场手动同步。仓库不接收个人资料、密钥、闭源内容或可执行脚本。

## 添加技能

在 main 分支添加 `skills/<id>/SKILL.md`，使用 UTF-8 编码。文件夹名与永久 ID 一致，仅使用小写英文字母、数字和短横线。同目录可放横向封面 `cover.webp`。

文件开头用两行独立的 `---` 包住 YAML 元数据，结束分隔符后填写完整 Markdown 指令。除 published 和 featured 外，下列字段使用字符串，数字形式的版本号请加引号。

| 字段 | 内容 |
| --- | --- |
| published | 布尔值，使用不带引号的 true 或 false。省略时默认不上架 |
| featured | 布尔值，设为 true 时标为精选。省略或 false 为普通技能 |
| id | 唯一且稳定的目录名 |
| name | 技能名称 |
| description | 简介 |
| category | 分类 |
| author | 作者 |
| version | 版本号 |
| license | 允许公开分发的许可证 |
| source | 原作 HTTPS 链接，原创可省略 |

每个技能遵循其自身许可，转载前核对授权并保留原始声明。每个技能只有一个入口 SKILL.md。可在同目录或子目录提供 Markdown 文件，例如 references/构图.md 或 templates/表格.md。正文中用相对于技能目录的路径指明何时查阅。额外的 .md 和 .markdown 文件会连同正文公开发布到索引，请先检查目录中没有私人笔记。隐藏文件和脚本不参与构建。

## 精选技能

在 SKILL.md 的 YAML 元数据中加入以下两行即可上架并标记为精选。

```yaml
published: true
featured: true
```

精选技能在支持此功能的画布中优先显示，用户仍需自行开启。删除 featured 字段或设为 false 可以取消精选，不会下架。未上架的技能即使标为精选也不会进入索引。

## 上架与下架

新技能建议先写 `published: false`。草稿需要有效的 YAML 元数据，暂时可以不写正文。准备好后改为 `published: true`，构建时才会校验并收录技能正文、封面路径和参考文件。请勿使用字符串或数字作为开关，类型错误会导致构建失败，保留上次成功生成的索引。

将已发布技能改回 `published: false` 或移除该字段即可下架。用户下次成功同步后，官方目录会反映变化。此开关与用户在聊天中启用技能的设置相互独立。

**仓库是公开的**，未上架的文件及提交历史仍可被访问。请勿上传私有或未获公开授权的内容。

## 发布和验证

推送后在 Actions 查看 Build skill catalog。校验通过后自动提交索引。修改正文请更新版本号，删除整个技能目录可下架。空列表会清空客户端的官方目录。请勿手动编辑索引。

本地可安装 PyYAML 6.0.2 后在仓库根目录运行 `python3 scripts/build.py`。首次使用 GitHub 网页添加文件时可直接输入包含目录的完整路径。
