# Linux 文件视图交换字典
对象键由文件系统、inode、inode 代次组成，`rev` 表示对象内容或配置修订。设备模拟的挂载记录把视图入口映射到实际目录对象，目录通过 `children` 关联相对子项。挂载按标识取当前修订。当前练习只涉及普通文件和目录，权限以模拟文件代理的定点读数为据。
使用 Linux POSIX ACL 的三类普通权限和命名补充组，暂不提供命名用户。owner_uid 匹配时使用 owner。否则计算进程匹配的 owning group 和 named_groups 权限并集，再应用 mask。无匹配组时用 other。遍历要求目标经过的目录执行许可，写入已有文件和在目录创建为不同操作。新建文件的 ACL 从父目录 default_acl 和创建者所请求的模式交集派生，演练新建文件使用 0666。默认 ACL 不直接决定既有文件访问。
`goals` 对指定视图与主体路径分别声明要保留的 `want` 和要收回的 `deny`。 `migration.approved` 给出可搬的真实对象，以及获准切换的单一入口。复制、新根切换和旧文件句柄是三个独立的现场状态，途中的较新目录修订可能包含新创建的子项。 `observed` 报告代理动作或实地核验结果，`handles` 记录旧代次已打开访问。

对端操作与随请求提供的业务键如下。完整请求还带有交换协议的 id。

- `set-acl` 对应 `object`、`rev`、`access_acl`、`default_acl`。
- `prepare-copy` 对应 `source`、`target`、`approved`、`rev`。
- `switch-mount` 对应 `mount`、`old_root`、`new_root`、`rev`。
- `close-legacy-handle` 对应 `handle`、`object`、`rev`。
- `verify-access` 对应 `view`、`principal`、`path`、`operation`。
