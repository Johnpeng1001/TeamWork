# 中国传媒大学 · 校园活动报名系统（课堂演示项目）

第8讲《开发框架及团队协作开发》配套演示代码，对应 PPT 第2课时 Flask 入门实战。

> 注：预置活动数据（名称、日期、地点、主办方）均为教学演示虚构，不对应任何真实活动。

## 运行方法

```bash
pip install flask
python app.py
```

浏览器打开 <http://127.0.0.1:5000>

## 项目结构

```
demo_cuc_events/
├── app.py                  # Flask 主程序（路由全部写在这里）
├── data/
│   ├── activities.json     # 活动数据（文件存储，复用第4讲JSON知识）
│   └── signups.json        # 报名数据（报名后自动生成）
├── templates/              # Jinja2 模板（Flask 默认目录，名字不能改）
│   ├── base.html           # 母版：导航栏 + 统一样式
│   ├── index.html          # 首页：活动列表
│   ├── activity.html       # 活动详情 + 报名表单
│   └── 404.html            # 自定义404页面
└── README.md
```

## 四条路由（对应 PPT 第11~15页）

| 路由 | 方法 | 作用 |
|------|------|------|
| `/` | GET | 活动列表首页 |
| `/activity/<int:activity_id>` | GET | 活动详情（动态路由） |
| `/signup/<int:activity_id>` | GET/POST | 报名表单（GET显示 / POST提交） |
| `/api/events` | GET | JSON 接口（前后端分离雏形） |

## 报名名额上限

活动数据 `data/activities.json` 中的 `capacity` 字段表示该活动的报名名额上限：

```json
{
  "id": 1,
  "name": "广苑之春 · 校园歌声汇",
  "capacity": 3
}
```

- 首页和活动详情页显示“已报名人数 / 名额上限”，并显示剩余名额或“名额已满”。
- 名额已满时详情页不再显示报名表单；即使绕过页面直接提交 POST，服务端也会拒绝并提示“名额已满”。
- `capacity` 省略、为 `0` 或负数时视为不限名额，兼容旧数据。
- 报名写入时用锁串行化“读取-检查-写入”，避免并发提交导致超员（仅适用于单进程开发服务器；多进程部署需改用数据库事务）。
- `/api/events` 接口会额外返回 `capacity`、`signup_count`、`remaining`、`full` 字段。

## 课堂演示建议

1. 先跑起来看效果 → 再讲代码（先看到结果，再理解实现）
2. 故意输错学号触发校验 → 展示服务端校验与 flash 提示
3. 打开 `/api/events` → 对比 JSON 与网页的区别，引出前后端分离
4. 用 Trae 打开本项目，提问"报名接口有并发覆盖问题吗" → 引出第3课时 Git 回退价值
