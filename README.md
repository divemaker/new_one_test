# 简历优化 Agent

基于DeepSeek API的智能简历优化Agent应用，帮助用户分析简历与目标岗位的匹配度，并生成优化后的简历。

## 功能特性

- **智能分析**：分析简历与职位描述的匹配度
- **缺口识别**：识别简历中的技能和经验缺口
- **优化建议**：提供具体的简历优化建议
- **简历优化**：生成优化后的简历内容
- **纯文本处理**：支持纯文本格式的简历和职位描述
- **多Agent架构**：采用模块化的Agent设计

## Agent架构

应用采用多Agent架构，包含以下核心Agent：

1. **主协调Agent (Orchestrator Agent)**：协调整个优化流程
2. **分析匹配Agent (Analyzer Agent)**：分析简历与JD的匹配度
3. **优化生成Agent (Optimizer Agent)**：生成优化后的简历

## 技术栈

- **后端框架**: Python FastAPI
- **AI集成**: DeepSeek API
- **容器化**: Docker + Docker Compose
- **环境管理**: python-dotenv

## 快速开始

### 环境要求

- Python 3.11+
- Docker 20.10+ (可选)
- DeepSeek API Key

### 1. 克隆项目

```bash
git clone <repository-url>
cd resume-optimizer-agent
```

### 2. 配置环境变量

复制环境变量模板文件：

```bash
cp .env.example .env
```

编辑 `.env` 文件，设置你的DeepSeek API Key：

```env
DEEPSEEK_API_KEY=your_deepseek_api_key_here
DEEPSEEK_API_BASE=https://api.deepseek.com
APP_HOST=0.0.0.0
APP_PORT=8000
DEBUG=true
MAX_TOKENS=4096
TEMPERATURE=0.7
```

### 3. 安装依赖

#### 使用Python虚拟环境：

```bash
# 创建虚拟环境
python -m venv venv

# 激活虚拟环境
# Windows:
venv\Scripts\activate
# Linux/Mac:
source venv/bin/activate

# 安装依赖
pip install -r requirements.txt
```

#### 使用Docker：

```bash
# 构建Docker镜像
docker build -t resume-optimizer-agent .

# 或使用docker-compose
docker-compose build
```

### 4. 运行应用

#### 使用Python直接运行：

```bash
python main.py
```

应用将在 `http://localhost:8000` 启动。

#### 使用Docker运行：

```bash
# 使用Docker运行
docker run -p 8000:8000 --env-file .env resume-optimizer-agent

# 或使用docker-compose
docker-compose up
```

### 5. 验证安装

访问以下端点验证应用是否正常运行：

- `http://localhost:8000/` - 欢迎页面
- `http://localhost:8000/health` - 健康检查
- `http://localhost:8000/status` - Agent状态
- `http://localhost:8000/docs` - API文档 (Swagger UI)

## API接口

### 1. 分析简历

**端点**: `POST /analyze`

**请求体**:
```json
{
  "resume_text": "你的简历文本内容...",
  "job_description": "职位描述文本内容...",
  "user_confirmation": false
}
```

**响应**:
```json
{
  "highlights": ["匹配亮点1", "匹配亮点2"],
  "gaps": ["技能缺口1", "技能缺口2"],
  "suggestions": ["优化建议1", "优化建议2"],
  "match_score": 0.75,
  "resume_analysis": {...},
  "jd_analysis": {...},
  "status": "completed"
}
```

### 2. 优化简历

**端点**: `POST /optimize`

**请求体**:
```json
{
  "resume_text": "你的简历文本内容...",
  "job_description": "职位描述文本内容...",
  "user_confirmation": true
}
```

**响应**:
```json
{
  "optimized_resume": "优化后的简历内容...",
  "analysis": {...},
  "optimization_notes": ["优化说明1", "优化说明2"],
  "original_length": 1500,
  "optimized_length": 1800,
  "changes_applied": true,
  "status": "completed"
}
```

### 3. 系统状态

- `GET /status` - 获取Agent状态
- `GET /usage` - 获取API使用统计

## 使用示例

### Python客户端示例

```python
import requests
import json

# API基础URL
BASE_URL = "http://localhost:8000"

# 1. 分析简历
def analyze_resume(resume_text, job_description):
    url = f"{BASE_URL}/analyze"
    payload = {
        "resume_text": resume_text,
        "job_description": job_description,
        "user_confirmation": False
    }

    response = requests.post(url, json=payload)
    return response.json()

# 2. 优化简历
def optimize_resume(resume_text, job_description):
    url = f"{BASE_URL}/optimize"
    payload = {
        "resume_text": resume_text,
        "job_description": job_description,
        "user_confirmation": True
    }

    response = requests.post(url, json=payload)
    return response.json()

# 使用示例
if __name__ == "__main__":
    resume = """张三
Python开发工程师

技能：
• Python编程
• FastAPI框架
• Docker基础

项目经验：
1. 智能客服系统开发"""

    jd = """AI Agent开发工程师

岗位职责：
1. 开发基于LLM的智能体系统
2. 使用Python和FastAPI构建后端服务
3. 容器化部署应用

任职要求：
1. 熟练掌握Python编程
2. 了解Docker容器技术
3. 有AI相关项目经验者优先"""

    # 分析简历
    analysis_result = analyze_resume(resume, jd)
    print("分析结果:", json.dumps(analysis_result, indent=2, ensure_ascii=False))

    # 优化简历
    optimization_result = optimize_resume(resume, jd)
    print("优化后的简历:", optimization_result["optimized_resume"])
```

### cURL示例

```bash
# 分析简历
curl -X POST "http://localhost:8000/analyze" \
  -H "Content-Type: application/json" \
  -d '{
    "resume_text": "你的简历文本...",
    "job_description": "职位描述文本...",
    "user_confirmation": false
  }'

# 优化简历
curl -X POST "http://localhost:8000/optimize" \
  -H "Content-Type: application/json" \
  -d '{
    "resume_text": "你的简历文本...",
    "job_description": "职位描述文本...",
    "user_confirmation": true
  }'
```

## 项目结构

```
resume-optimizer-agent/
├── src/                    # 源代码目录
│   ├── agents/            # Agent实现
│   │   ├── __init__.py
│   │   ├── base_agent.py      # Agent基类
│   │   ├── orchestrator_agent.py  # 主协调Agent
│   │   ├── analyzer_agent.py      # 分析匹配Agent
│   │   ├── optimizer_agent.py     # 优化生成Agent
│   │   └── agent_manager.py       # Agent管理器
│   ├── api/               # API集成
│   │   ├── __init__.py
│   │   └── deepseek_client.py     # DeepSeek API客户端
│   ├── prompts/           # Prompt模板
│   │   ├── __init__.py
│   │   └── resume_prompts.py      # 简历相关Prompt
│   └── tools/             # 工具函数
│       ├── __init__.py
│       └── text_tools.py          # 文本处理工具
├── tests/                 # 测试目录
├── main.py               # 主程序入口
├── requirements.txt      # Python依赖
├── Dockerfile           # Docker构建文件
├── docker-compose.yml   # Docker Compose配置
├── .env.example         # 环境变量模板
├── README.md            # 项目说明文档
└── target.txt           # 项目需求说明
```

## Agent设计说明

### 主协调Agent (Orchestrator Agent)
- 负责协调整个优化流程
- 验证输入数据
- 调度分析任务和优化任务
- 聚合最终结果

### 分析匹配Agent (Analyzer Agent)
- 提取简历结构化信息
- 分析职位描述要求
- 计算匹配度分数
- 识别技能缺口和匹配亮点
- 生成优化建议

### 优化生成Agent (Optimizer Agent)
- 分析优化建议
- 增强简历内容
- 重构简历结构
- 生成优化后的简历文本
- 提供优化说明

## 配置说明

### 环境变量

| 变量名 | 默认值 | 说明 |
|--------|--------|------|
| DEEPSEEK_API_KEY | (必填) | DeepSeek API密钥 |
| DEEPSEEK_API_BASE | https://api.deepseek.com | DeepSeek API基础URL |
| APP_HOST | 0.0.0.0 | 应用监听主机 |
| APP_PORT | 8000 | 应用监听端口 |
| DEBUG | false | 调试模式 |
| MAX_TOKENS | 4096 | LLM最大token数 |
| TEMPERATURE | 0.7 | LLM温度参数 |

### 无API Key模式

如果没有配置DeepSeek API Key，应用将在模拟模式下运行：
- 分析匹配Agent使用规则引擎进行简单分析
- 优化生成Agent使用模板进行基本优化
- 所有功能仍可用，但效果有限

## 开发指南

### 添加新的Agent

1. 在 `src/agents/` 目录下创建新的Agent类
2. 继承 `BaseAgent` 基类
3. 实现 `process()` 方法
4. 在 `agent_manager.py` 中注册新Agent

### 添加新的工具

1. 在 `src/tools/` 目录下添加工具函数
2. 在Agent的 `_register_default_tools()` 方法中注册工具
3. 使用 `execute_tool()` 方法调用工具

### 添加新的Prompt模板

1. 在 `src/prompts/` 目录下添加Prompt模板
2. 在DeepSeek客户端中调用相应的Prompt

## 测试

运行测试：

```bash
# 安装测试依赖
pip install pytest pytest-asyncio

# 运行测试
pytest tests/
```

## 部署

### Docker部署

```bash
# 构建镜像
docker build -t resume-optimizer-agent:latest .

# 运行容器
docker run -d \
  --name resume-optimizer \
  -p 8000:8000 \
  --env-file .env \
  resume-optimizer-agent:latest
```

### Docker Compose部署

```bash
# 启动服务
docker-compose up -d

# 查看日志
docker-compose logs -f

# 停止服务
docker-compose down
```

### 云平台部署

支持部署到以下平台：
- AWS ECS/EKS
- Google Cloud Run
- Azure Container Instances
- 任何支持Docker的云平台

## 故障排除

### 常见问题

1. **API Key未配置**
   - 症状：Agent状态显示 `llm_configured: false`
   - 解决：检查 `.env` 文件中的 `DEEPSEEK_API_KEY` 配置

2. **端口被占用**
   - 症状：应用启动失败，端口8000已被占用
   - 解决：修改 `APP_PORT` 环境变量或停止占用端口的进程

3. **Docker构建失败**
   - 症状：`docker build` 命令失败
   - 解决：检查网络连接，确保能访问Python包索引

4. **API响应慢**
   - 症状：分析/优化请求响应时间长
   - 解决：检查网络连接，调整 `MAX_TOKENS` 减少响应大小

### 日志查看

```bash
# 查看应用日志
docker-compose logs resume-optimizer

# 查看实时日志
docker-compose logs -f resume-optimizer
```

## 贡献指南

1. Fork项目
2. 创建功能分支 (`git checkout -b feature/amazing-feature`)
3. 提交更改 (`git commit -m 'Add amazing feature'`)
4. 推送到分支 (`git push origin feature/amazing-feature`)
5. 创建Pull Request

## 许可证

MIT License

## 联系方式

如有问题或建议，请通过以下方式联系：
- 提交GitHub Issue
- 发送邮件至项目维护者

---

**注意**：本项目为示例项目，实际使用时请确保遵守相关法律法规和API使用条款。