# DemoCodes

中国传媒大学程序设计课程 Flask 教学演示项目，包含两个示例：

- `hello_cuc.py`：第一个 Flask 应用（最小可运行示例）
- `demo_cuc_events/`：校园活动报名系统（路由、Jinja2 模板、表单处理、JSON 接口）

## 项目结构

```
DemoCodes/
├── hello_cuc.py            # 第一个 Flask 应用
├── pyproject.toml          # 项目依赖声明（Flask）
├── uv.lock                 # 依赖锁定文件
├── demo_cuc_events/        # 校园活动报名系统
│   ├── app.py              # Flask 主程序
│   ├── data/               # 活动数据与报名数据（JSON 文件存储）
│   ├── templates/          # Jinja2 模板
│   └── README.md           # 子项目说明
└── README.md
```

## 环境要求

- Python >= 3.14（见 `pyproject.toml`）
- Flask >= 3.1.3

## 运行方法

### 使用 uv（推荐）

```bash
uv sync
uv run python hello_cuc.py
```

或运行活动报名系统：

```bash
uv sync
uv run python demo_cuc_events/app.py
```

### 使用 pip

```bash
pip install flask
python hello_cuc.py
# 或
python demo_cuc_events/app.py
```

两个示例都监听 <http://127.0.0.1:5000>，请一次只运行一个。

## demo_cuc_events 功能

| 路由 | 方法 | 作用 |
|------|------|------|
| `/` | GET | 活动列表首页 |
| `/activity/<int:activity_id>` | GET | 活动详情 |
| `/signup/<int:activity_id>` | GET/POST | 报名表单（含服务端校验） |
| `/cancel/<int:activity_id>` | POST | 取消报名（凭报名学号） |
| `/api/events` | GET | 返回活动列表 JSON 接口 |

活动详情页支持取消报名：输入报名时使用的11位学号即可删除对应报名记录，报名人数统计会同步更新。报名数据保存在 `demo_cuc_events/data/signups.json`（首次报名后自动生成，已加入 `.gitignore`，不会提交到仓库）。预置活动数据均为教学演示虚构内容，不对应任何真实活动。

更详细的课堂说明见 [demo_cuc_events/README.md](demo_cuc_events/README.md)。
