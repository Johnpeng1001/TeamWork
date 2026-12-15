# 中国传媒大学 · 校园活动报名系统（课堂演示项目）

第8讲《开发框架及团队协作开发》配套演示代码，对应 PPT 第2课时 Flask 入门实战。

> 注：预置活动数据（名称、日期、地点、主办方）均为教学演示虚构，不对应任何真实活动。

## 已实现功能

- 首页活动列表，支持按活动名称、地点、主办方、简介进行关键词搜索（首页搜索框，或访问 `/?q=关键词`）
- 活动详情、报名表单提交、重复报名校验
- 活动列表 JSON 接口 `/api/events`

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

## 课堂演示建议

1. 先跑起来看效果 → 再讲代码（先看到结果，再理解实现）
2. 故意输错学号触发校验 → 展示服务端校验与 flash 提示
3. 打开 `/api/events` → 对比 JSON 与网页的区别，引出前后端分离
4. 用 Trae 打开本项目，提问"报名接口有并发覆盖问题吗" → 引出第3课时 Git 回退价值
