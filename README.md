# 培养方案查询系统

## 项目简介
西南财经大学 & 上海财经大学培养方案跨校查询对比系统（数据库课程设计）

## 技术栈
- FastAPI
- SQLAlchemy
- SQLite / PostgreSQL

## 运行方式
1. 安装依赖: 'pip install -r requirements.txt'
2. 初始化数据库: 'python init_db.py'
3. 启动服务: 'uvicorn app.main:app --reload'
4. 访问 Swagger 文档: http://127.0.0.1:8000/docs