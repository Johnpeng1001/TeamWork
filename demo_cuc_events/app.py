# -*- coding: utf-8 -*-
"""
中国传媒大学 校园活动报名系统（课堂演示项目）
对应第8讲 PPT：路由 / Jinja2模板 / 表单处理 / JSON接口
运行方法：
    pip install flask
    python app.py
    浏览器打开 http://127.0.0.1:5000
"""
import json
import os

from flask import (Flask, flash, redirect, render_template, request,
                   url_for)

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
ACT_FILE = os.path.join(BASE_DIR, "data", "activities.json")
SIGNUP_FILE = os.path.join(BASE_DIR, "data", "signups.json")

app = Flask(__name__)
app.secret_key = "cuc-demo-secret"  # flash消息需要，课堂演示用


# ---------- 数据读写（复用第4讲文件操作 + JSON 知识） ----------
def load_json(path, default):
    """读取JSON文件；文件不存在或损坏时返回默认值"""
    if not os.path.exists(path):
        return default
    try:
        with open(path, "r", encoding="utf-8") as f:
            return json.load(f)
    except (json.JSONDecodeError, OSError):
        return default


def save_json(path, data):
    """把列表/字典写入JSON文件"""
    with open(path, "w", encoding="utf-8") as f:
        json.dump(data, f, ensure_ascii=False, indent=2)


# ---------- 路由1：首页 = 活动列表 ----------
@app.route("/")
def index():
    activities = load_json(ACT_FILE, [])
    signups = load_json(SIGNUP_FILE, [])
    # 统计每个活动的报名人数，传给模板显示
    counts = {}
    for s in signups:
        counts[s["activity_id"]] = counts.get(s["activity_id"], 0) + 1
    return render_template("index.html", activities=activities, counts=counts)


# ---------- 路由2：活动详情（动态路由，URL里带活动编号） ----------
@app.route("/activity/<int:activity_id>")
def detail(activity_id):
    activities = load_json(ACT_FILE, [])
    activity = None
    for a in activities:
        if a["id"] == activity_id:
            activity = a
            break
    if activity is None:  # 没找到 -> 404
        return render_template("404.html"), 404
    signups = load_json(SIGNUP_FILE, [])
    members = [s["name"] for s in signups if s["activity_id"] == activity_id]
    return render_template("activity.html", activity=activity, members=members)


# ---------- 路由3：报名（GET显示表单 / POST处理提交） ----------
@app.route("/signup/<int:activity_id>", methods=["GET", "POST"])
def signup(activity_id):
    activities = load_json(ACT_FILE, [])
    activity = next((a for a in activities if a["id"] == activity_id), None)
    if activity is None:
        return render_template("404.html"), 404

    if request.method == "POST":
        name = request.form.get("name", "").strip()
        student_id = request.form.get("student_id", "").strip()
        college = request.form.get("college", "").strip()

        # 服务端校验（PPT第14页例子）
        if not name or not student_id or not college:
            flash("报名失败：姓名、学号、学院都不能为空！", "error")
        elif len(student_id) != 11 or not student_id.isdigit():
            flash("报名失败：学号应为11位数字（中传学号规则）", "error")
        else:
            signups = load_json(SIGNUP_FILE, [])
            dup = [s for s in signups
                   if s["activity_id"] == activity_id and s["student_id"] == student_id]
            if dup:
                flash("报名失败：该学号已经报过名了，不要重复报名～", "error")
            else:
                signups.append({"activity_id": activity_id,
                                "name": name,
                                "student_id": student_id,
                                "college": college})
                save_json(SIGNUP_FILE, signups)
                flash("报名成功！我们会在活动前短信通知你。", "success")
        return redirect(url_for("detail", activity_id=activity_id))

    # GET：显示报名表单
    return render_template("activity.html", activity=activity, members=[])


# ---------- 路由4：取消报名（根据活动编号和学号删除报名记录） ----------
@app.route("/cancel/<int:activity_id>", methods=["POST"])
def cancel_signup(activity_id):
    activities = load_json(ACT_FILE, [])
    activity = next((a for a in activities if a["id"] == activity_id), None)
    if activity is None:
        return render_template("404.html"), 404

    student_id = request.form.get("student_id", "").strip()
    if len(student_id) != 11 or not student_id.isdigit():
        flash("取消失败：学号应为11位数字（中传学号规则）", "error")
        return redirect(url_for("detail", activity_id=activity_id))

    signups = load_json(SIGNUP_FILE, [])
    remaining = [s for s in signups
                 if not (s["activity_id"] == activity_id
                         and s["student_id"] == student_id)]
    if len(remaining) == len(signups):
        flash("取消失败：没有找到该学号在本活动的报名记录。", "error")
    else:
        save_json(SIGNUP_FILE, remaining)
        flash("取消报名成功！期待下次活动再见。", "success")
    return redirect(url_for("detail", activity_id=activity_id))


# ---------- 路由5：JSON接口（给手机App/小程序用的数据格式） ----------
@app.route("/api/events")
def api_events():
    activities = load_json(ACT_FILE, [])
    return {"code": 0, "count": len(activities), "events": activities}


# ---------- 自定义404页面 ----------
@app.errorhandler(404)
def page_not_found(e):
    return render_template("404.html"), 404


if __name__ == "__main__":
    app.run(debug=True)
