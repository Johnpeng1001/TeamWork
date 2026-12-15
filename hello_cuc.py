# hello_cuc.py —— 第一个Flask应用
from flask import Flask

app = Flask(__name__)


@app.route("/")            # 路标：访问首页时
def index():               # 视图函数：接待请求
    return "中国传媒大学 · 程序设计课程主页"


if __name__ == "__main__":
    app.run(debug=True)    # 启动开发服务器
