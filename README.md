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
- DeepSeek API Key（可选，无API Key可使用模拟模式）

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

编辑 `.env` 文件，设置你的DeepSeek API Key（如无API Key可留空，使用模拟模式）：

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

## 如何使用main.py和修改简历

### 方式一：启动Web API服务（推荐）

1. **启动服务**：
   ```bash
   python main.py
   ```

2. **调用API修改简历**：
   - 提供简历文本和目标职位描述
   - 调用 `/analyze` 端点分析匹配度
   - 调用 `/optimize` 端点生成优化版本

3. **获取优化结果**：
   - 优化后的简历文本
   - 匹配度分析报告
   - 优化说明和建议

### 方式二：直接使用Python代码（无需启动服务）

参考 `example_usage.py`，直接调用Agent管理器：

```python
import asyncio
from src.agents.agent_manager import AgentManager

async def optimize_resume_directly(resume_text, job_description):
    # 初始化管理器
    manager = AgentManager()
    await manager.initialize(use_llm=False)  # use_llm=True需要API Key

    # 分析简历
    analysis = await manager.analyze_resume(resume_text, job_description)
    print(f"匹配度: {analysis.get('match_score', 0):.2%}")

    # 优化简历（需要user_confirmation=True）
    optimization = await manager.optimize_resume(
        resume_text, job_description, user_confirmation=True
    )

    # 获取优化结果
    optimized_resume = optimization.get('optimization', {}).get('optimized_resume')
    return optimized_resume

# 运行
asyncio.run(optimize_resume_directly("简历文本", "职位描述"))
```

### 完整工作流程

1. **准备输入数据**：
   - 纯文本格式的简历内容
   - 目标岗位的职位描述文本

2. **分析匹配度**：
   ```bash
   curl -X POST "http://localhost:8000/analyze" \
     -H "Content-Type: application/json" \
     -d '{
       "resume_text": "你的简历文本...",
       "job_description": "职位描述文本...",
       "user_confirmation": false
     }'
   ```

3. **生成优化版本**：
   ```bash
   curl -X POST "http://localhost:8000/optimize" \
     -H "Content-Type: application/json" \
     -d '{
       "resume_text": "你的简历文本...",
       "job_description": "职位描述文本...",
       "user_confirmation": true
     }'
   ```

4. **应用优化结果**：
   - 复制优化后的简历文本
   - 参考分析建议进行进一步优化
   - 根据优化说明调整简历结构

### 关键注意事项

1. **API Key配置**：
   - 在 `.env` 文件中设置 `DEEPSEEK_API_KEY` 以获得最佳效果
   - 无API Key时使用模拟模式，功能有限

2. **优化确认**：
   - `/optimize` 端点需要 `"user_confirmation": true`
   - 这是安全措施，防止意外修改

3. **输入格式**：
   - 只支持纯文本格式
   - 简历和职位描述都应为字符串

4. **快速测试**：
   ```bash
   # 运行示例脚本
   python example_usage.py

   # 访问API文档
   http://localhost:8000/docs
   ```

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

### Python客户端完整示例

```python
import requests
import json

BASE_URL = "http://localhost:8000"

def analyze_and_optimize(resume, jd):
    """完整的简历分析和优化流程"""

    # 1. 分析简历匹配度
    print("正在分析简历匹配度...")
    analysis = requests.post(f"{BASE_URL}/analyze", json={
        "resume_text": resume,
        "job_description": jd,
        "user_confirmation": False
    }).json()

    print(f"匹配度: {analysis['match_score']:.2%}")
    print("匹配亮点:", analysis['highlights'][:3])
    print("主要缺口:", analysis['gaps'][:3])
    print("优化建议:", analysis['suggestions'][:3])

    # 2. 优化简历内容
    print("\n正在生成优化后的简历...")
    optimization = requests.post(f"{BASE_URL}/optimize", json={
        "resume_text": resume,
        "job_description": jd,
        "user_confirmation": True  # 必须为True才能优化
    }).json()

    print(f"原始长度: {optimization['original_length']} 字符")
    print(f"优化后长度: {optimization['optimized_length']} 字符")
    print("优化说明:", optimization['optimization_notes'][:3])

    # 3. 返回优化结果
    optimized_resume = optimization['optimized_resume']
    print("\n优化后的简历片段（前200字符）:")
    print("-" * 50)
    print(optimized_resume[:200] + "..." if len(optimized_resume) > 200 else optimized_resume)
    print("-" * 50)

    return {
        "optimized_resume": optimized_resume,
        "analysis": analysis,
        "optimization": optimization
    }

# 使用示例
if __name__ == "__main__":
    # 示例简历
    my_resume = """张三
Python开发工程师

联系方式：
• 邮箱：zhangsan@example.com
• 电话：13800138000

技能：
• Python编程（3年经验）
• FastAPI框架开发
• Docker基础使用
• Git版本控制

工作经历：
2022.01 - 至今 | ABC科技有限公司 | Python开发工程师
• 负责后端API开发，使用FastAPI框架
• 参与智能客服系统开发，集成LLM实现基础问答功能
• 使用Docker部署应用

2020.07 - 2021.12 | XYZ软件公司 | 初级Python开发
• 参与数据分析平台开发
• 使用Pandas进行数据处理
• 编写自动化测试脚本

项目经验：
1. 智能客服系统（2022.03 - 2022.12）
   • 技术栈：Python, FastAPI, OpenAI API, Docker
   • 职责：后端API开发，集成LLM实现智能问答
   • 成果：系统日处理咨询量1000+

2. 数据分析平台（2020.09 - 2021.06）
   • 技术栈：Python, Pandas, Matplotlib, Flask
   • 职责：数据处理模块开发，可视化图表生成
   • 成果：提升数据处理效率30%

教育背景：
2016.09 - 2020.06 | 华东理工大学 | 计算机科学与技术 | 本科"""

    # 示例职位描述
    my_jd = """# AI Agent 开发工程师

## 岗位职责

- 参与 AI 智能体（Agent）系统的设计与开发，打造能理解、规划并执行任务的智能应用
- 构建基于大语言模型的记忆、工具调用与多智能体协作能力
- 参与设计 AI 驱动的交互流程，提升产品的智能化与易用性
- 探索 Agent 在真实业务场景中的落地，如智能助手、自动化工作流、内容生成等
- 与产品和算法团队协作，快速迭代并上线新功能

## 技术栈

- Python / JavaScript / TypeScript
- OpenAI / Claude / Gemini / DeepSeek 等主流大模型 API
- 向量数据库、工具调用、智能体框架

## 任职要求

### 必备条件

- 本科及以上在读，计算机相关专业优先
- 熟悉至少一门编程语言（Python / JavaScript / TypeScript）
- 对大语言模型（LLM）和 AI Agent 有好奇心，愿意主动学习
- 逻辑清晰，态度认真，能与团队顺畅沟通

### 加分项

- 有前后端项目开发经验
- 了解向量数据库、RAG、智能体框架等技术
- 对 AI 产品有自己的想法"""

    # 执行分析和优化
    result = analyze_and_optimize(my_resume, my_jd)

    # 保存优化结果
    with open("optimized_resume.txt", "w", encoding="utf-8") as f:
        f.write(result["optimized_resume"])

    print("\n优化后的简历已保存到 optimized_resume.txt")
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
├── example_usage.py      # 使用示例脚本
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