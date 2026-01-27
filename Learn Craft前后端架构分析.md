## LearnCraft前后端架构分析
### **学生社团平台：前端开发终版指南 (Vue 3)**

你好，作为平台的前端开发者，你的任务是使用 Vue 3 生态系统构建一个现代、响应式、可扩展的单页应用（SPA）。应用需要提供优秀的用户体验，并与后端 RESTful API 进行高效的数据交互。

#### **核心职责**

*   **UI/UX 实现**：构建美观、直观且完全响应式的用户界面。
*   **组件化架构**：设计和开发一套可复用、高内聚、低耦合的 Vue 组件。
*   **状态管理**：使用 Pinia 高效管理整个应用的全局和模块化状态。
*   **API 集成**：与后端服务进行无缝的认证和数据通信。
*   **模块化设计**：确保前端架构支持未来的插件化扩展，实现“乐高原则”。

---

#### **最终技术栈**

| Component          | Technology/Library                                   | Purpose                                               |
| ------------------ | ---------------------------------------------------- | ----------------------------------------------------- |
| **框架 (Framework)**   | Vue 3 (Composition API)                              | 核心开发框架，提供响应式和组件化能力。                  |
| **构建工具 (Build Tool)** | Vite                                                 | 提供极速的开发服务器和优化的生产构建。                  |
| **路由 (Routing)**     | Vue Router                                           | 管理应用的客户端路由和页面导航。                        |
| **状态管理 (State)**   | Pinia                                                | 类型安全、模块化的 Vue 状态管理库。                     |
| **HTTP 客户端**        | Axios                                                | 用于与后端 RESTful API 进行通信。                     |
| **样式 (Styling)**     | CSS3 / SCSS (推荐)                                   | 编写组件样式，推荐使用模块化 CSS (`<style scoped>`)。 |
| **代码规范 (Linting)**   | ESLint + Prettier                                    | 保证代码风格统一和质量。                              |
| **容器化 (Container)** | Docker + Nginx                                       | 用于构建生产环境的静态文件服务镜像。                  |

---

#### **项目功能与实现要点 (Features & Implementation)**

你需要实现以下所有功能模块：

##### **1. 公共访问模块 (无需登录)**

这些是所有访客都能看到的核心展示页面。

*   **Homepage**:
    *   **功能**: 介绍教学系统，提供核心导航入口。
    *   **实现**: 创建一个 `Home.vue` 视图，可能包含一些静态介绍和动态加载的亮点内容（如下一级的解锁要求）。
*   **Levels Page**:
    *   **功能**: 展示所有3个等级及其包含的章节和要求。
    *   **实现**: 创建 `Levels.vue` 视图。通过调用后端 API (`GET /api/levels`) 获取数据，并使用 `v-for` 循环渲染可复用的 `<LevelCard>` 组件。
*   **Badge Catalog**:
    *   **功能**: 以网格视图展示所有可用徽章。
    *   **实现**: 创建 `BadgeCatalog.vue` 视图。调用 `GET /api/badges` 获取徽章列表，渲染 `<BadgeIcon>` 或 `<BadgeCard>` 组件。
*   **Badge Detail Page**:
    *   **功能**: 显示徽章的详细描述、要求以及获得该徽章的学生列表。
    *   **实现**: 创建动态路由 `path: '/badges/:id'` 对应的 `BadgeDetail.vue` 视图。在页面加载时，根据路由参数 `id` 调用 `GET /api/badges/:id` 获取徽章详情和获得者列表。
*   **Leaderboard**:
    *   **功能**: 按徽章数量对学生进行排名。
    *   **实现**: 创建 `Leaderboard.vue` 视图。调用 `GET /api/leaderboard` 获取排名数据并渲染。

##### **2. 用户认证与个人中心模块 (需登录)**

这部分功能围绕已登录用户展开。

*   **用户注册与登录**:
    *   **功能**: 提供注册和登录表单。
    *   **实现**: 创建 `Login.vue` 和 `Register.vue` 视图。表单提交时，调用后端 API (`POST /api/register`, `POST /api/auth/token`)。
*   **JWT 认证流程**:
    *   **功能**: 管理用户登录状态。
    *   **实现**:
        1.  在 Pinia 中创建一个 `authStore`，用于存储用户状态（`isAuthenticated`）、用户信息和 JWT。
        2.  登录成功后，将从后端获取的 JWT 存储起来（推荐存储在 `httpOnly` Cookie 中由后端设置，前端无需直接操作；如果不行，则存入 `LocalStorage`）。
        3.  配置 Axios 实例，创建一个请求拦截器，在每个发往后端的请求头中自动附加 `Authorization: Bearer <token>`。
        4.  使用 Vue Router 的导航守卫 (`beforeEach`) 来保护需要登录才能访问的路由。
*   **个人主页 (Personal Profile)**:
    *   **功能**: 展示用户的个人信息、当前等级、已获徽章和学习进度。
    *   **实现**: 创建 `Profile.vue` 视图。通过 `GET /api/users/me` 获取当前用户的数据。
*   **进度追踪 (Progress Tracking)**:
    *   **功能**: 可视化展示用户已完成的章节和徽章。
    *   **实现**: 在个人主页中，创建如图表或进度条之类的组件 (`<ProgressChart>`)，根据用户数据动态渲染。
*   **个人资料更新与头像上传**:
    *   **功能**: 允许用户修改个人信息和上传头像。
    *   **实现**: 在个人主页提供编辑功能，通过 `PUT /api/users/me` 更新文本信息，通过 `POST /api/users/me/avatar`（或类似接口）上传头像图片。

##### **3. 管理员模块 (需管理员权限)**

为社团管理员提供后台管理功能。

*   **Admin Dashboard**:
    *   **功能**: 提供一个集中的管理界面，用于用户管理和徽章授予。
    *   **实现**:
        1.  创建一个独立的后台布局组件。
        2.  路由配置中，为所有 `/admin/*` 路径添加一个额外的权限校验，确保只有管理员角色的用户可以访问。
        3.  开发用户管理表格，调用 `GET /api/admin/users`。
        4.  开发徽章授予界面，允许管理员选择用户和徽章，然后调用 `POST /api/admin/users/{user_id}/badges`。

---

#### **核心架构：模块化插件系统 (LEGO Principle)**

这是项目的最终架构目标，需要在设计之初就考虑进去。

*   **目标**: 平台的核心功能是稳定的，但新功能（例如“论坛”、“活动日历”等）可以作为独立的插件被社区开发并集成进来，只需修改配置文件即可启用。
*   **前端实现策略**:
    1.  **动态路由**: 在应用初始化时，读取一个配置文件（例如 `plugins.json`），该文件列出了所有启用的插件。根据配置，使用 Vite 的动态导入 `import()` 功能懒加载插件的路由模块，并通过 Vue Router 的 `router.addRoute()` 方法动态注册。
    2.  **动态组件**: 对于需要在主应用中嵌入的插件组件（例如在个人主页上显示一个小部件），可以使用 Vue 的 `<component :is="componentName">` 动态渲染。
    3.  **共享状态**: 如果插件需要自己的状态管理，它可以动态注册自己的 Pinia store 模块。
    4.  **标准化接口**: 定义清晰的插件开发规范，例如每个插件必须导出一个包含 `routes`、`components` 和 `stores` 的对象，主应用据此进行集成。

---

#### **开发与部署流程**

1.  **本地开发**:
    *   克隆 Gitee 仓库。
    *   在项目根目录运行 `docker-compose up --build` 来启动整个全栈环境（前端 Vite 开发服务器、后端 Python 服务、PostgreSQL 数据库）。
2.  **代码贡献**:
    *   严格遵循 `.eslintrc.js` 中定义的 Clean Code 标准。
    *   在 Kanban 板上认领任务。
    *   完成开发后提交 Pull Request，等待 Code Review。
3.  **生产构建**:
    *   Dockerfile 应使用**多阶段构建 (multi-stage builds)**：
        *   **阶段一 (build stage)**: 使用 `node` 镜像安装依赖并运行 `npm run build`。
        *   **阶段二 (final stage)**: 使用轻量级的 `nginx` 镜像，将第一阶段生成的 `dist` 目录下的静态文件复制到 Nginx 的服务目录中。
    *   这样可以确保最终的生产镜像非常小，不包含任何开发依赖。

---
### **第一部分：后端开发终版指南 (Python)**

你好，作为学生社团平台的后端开发者，你的核心任务是构建一个安全、高性能、可扩展的 API 服务。该服务将负责处理所有业务逻辑、数据持久化以及用户认证，并采用模块化的插件架构，以支持未来的社区驱动开发。

#### **最终技术栈**

| Component | Technology/Library | Purpose |
| :--- | :--- | :--- |
| **框架 (Framework)** | **FastAPI** | 高性能 Python Web 框架，自带数据校验和自动化 API 文档。 |
| **数据库 (Database)** | **PostgreSQL** | 成熟、可靠的关系型数据库。 |
| **ORM** | **SQLAlchemy** | 提供强大的对象关系映射，与数据库交互。 |
| **数据库迁移** | **Alembic** | 管理数据库 schema 的版本变更。 |
| **认证 (Auth)** | **JWT (JSON Web Tokens)** | 实现无状态、安全的 token 认证。 |
| **数据校验 (Validation)** | **Pydantic** | FastAPI 内置，用于定义和校验数据模型。 |
| **代码规范 (Linting)** | **Black + Flake8** | 保证代码风格统一和质量。 |
| **容器化 (Container)** | **Docker & Docker Compose** | 用于构建、编排和运行整个应用（后端、数据库、前端）。 |

---

#### **核心架构：模块化插件系统 ("LEGO Principle")**

这是整个后端设计的基石。你的目标不是构建一个单一的庞大应用，而是构建一个**核心应用**，它可以动态地加载和集成多个独立的**插件**。

*   **实现策略**:
    1.  **插件发现**: 主应用在启动时，会扫描一个指定的 `plugins/` 目录。
    2.  **标准化入口**: 每个插件都是一个独立的 Python 包，必须包含一个 `main.py` 文件，并导出一个 `register(app: FastAPI)` 函数。
    3.  **动态注册**: 主应用会依次调用每个已启用插件的 `register` 函数。插件在此函数内：
        *   使用 `app.include_router()` 注册自己的 API 路由 (`APIRouter`)。
        *   （如果需要）注册自己的 SQLAlchemy 模型，以便 Alembic 能够发现并进行数据库迁移。
        *   （如果需要）注册自定义的依赖项或中间件。
    4.  **配置驱动**: 在一个中央配置文件中（如 `settings.ini`），可以列出需要启用的插件列表。这使得添加或移除功能就像修改一行配置一样简单。

---

#### **功能实现与数据库设计**

##### **1. 数据库 Schema**

严格按照文档中 `5.4 Database Schema` 部分实现。使用 SQLAlchemy 的声明式模型定义以下表格，并利用 Alembic 创建初始迁移。

*   `Users`, `Levels`, `Chapters`, `Badges`, `User_Badges`, `User_Chapters`

**关键点**：密码字段 `password_hash` 绝不能存储明文密码，必须使用 `passlib` 等库进行哈希处理。

##### **2. 核心功能实现**

*   **用户认证与授权**:
    *   **注册**: 哈希用户密码后存入数据库。
    *   **登录**: 验证用户凭据，成功后生成一个包含 `user_id` 和 `exp` (过期时间) 的 JWT access token 和一个 refresh token。
    *   **路由保护**: 使用 FastAPI 的依赖注入系统 (`Depends`) 创建一个可复用的函数，该函数会验证请求头中的 `Authorization` bearer token。如果 token 无效或过期，则拒绝访问。
*   **管理后台功能**:
    *   实现一个角色或权限系统（例如，在 `Users` 表中增加一个 `is_admin` 布尔字段）。
    *   创建专门的管理员路由 (`/api/v1/admin/...`)，并使用依赖注入来确保只有管理员角色的用户才能访问。
    *   实现授予徽章、管理用户的核心逻辑。
*   **API 文档**:
    *   **FastAPI 会自动完成 90% 的工作**。你只需要为你的 Pydantic 模型和 API 路径操作函数编写清晰的 docstring 和描述，Swagger UI 和 ReDoc 就会自动生成交互式、专业级的 API 文档。

---

#### **开发与部署流程**

1.  **本地开发**:
    *   使用 `docker-compose.yml` 来编排后端服务、PostgreSQL 数据库和前端开发服务器。
    *   在后端容器中挂载代码卷（volume），实现热重载，方便开发。
    *   使用环境变量（`.env` 文件）管理数据库连接字符串、JWT 密钥等敏感信息。
2.  **代码贡献**:
    *   所有代码在提交前必须通过 `black` 和 `flake8` 的检查。
    *   遵循项目的 Git 工作流，通过 Pull Request 贡献代码。
3.  **生产部署**:
    *   为后端应用编写一个**多阶段构建 (multi-stage builds)** 的 `Dockerfile`。
        *   **阶段一 (build stage)**: 安装所有依赖项。
        *   **阶段二 (final stage)**: 从一个精简的 Python 基础镜像开始，仅复制必要的依赖和源代码，以确保生产镜像尽可能小和安全。
    *   使用 Gunicorn 或 Uvicorn 作为生产环境的 ASGI 服务器。

---

### **第二部分：前后端 API 接口规范 (V1)**

这份规范是前端和后端开发者之间协作的“契约”，所有 API 设计都应严格遵守。

#### **A. 通用原则**

1.  **Base URL**: 所有 API 路径均以 `/api/v1` 开头。例如：`https://yourdomain.com/api/v1`。
2.  **数据格式**: 所有请求体和响应体均为 `JSON` 格式。请求头需包含 `Content-Type: application/json`。
3.  **命名规范**: JSON 对象的键名（keys）使用**蛇形命名法 (snake_case)**。例如：`profile_picture`。
4.  **认证**:
    *   需要认证的接口，必须在请求头中携带 `Authorization` 字段。
    *   格式为 `Authorization: Bearer <your_jwt_access_token>`。
    *   未提供 token 或 token 无效/过期的请求，将返回 `401 Unauthorized`。

#### **B. 标准响应结构**

##### **成功响应 (HTTP Status `200`, `201`)**
```json
{
  "status": "success",
  "data": {
    // ...请求返回的数据对象或数组
  }
}
```

##### **错误响应 (HTTP Status `4xx`, `5xx`)**
```json
{
  "status": "error",
  "message": "A human-readable error description.",
  "details": { // (可选) 提供具体的字段错误或其他上下文信息
    "field_name": "Error message for this specific field."
  }
}
```
*   `400 Bad Request`: 请求数据格式错误或校验失败。`details` 字段会指明错误。
*   `401 Unauthorized`: 未认证或认证失败。
*   `403 Forbidden`: 已认证但无权访问该资源（例如，普通用户访问管理员接口）。
*   `404 Not Found`: 请求的资源不存在。
*   `500 Internal Server Error`: 服务器内部错误。

---

#### **C. Endpoint 定义**

##### **1. 认证 (Authentication)**

*   **`POST /auth/register`**
    *   **描述**: 用户注册。
    *   **认证**: `Public`
    *   **请求体**: `{ "username": "string", "email": "string", "password": "string" }`
    *   **成功响应 (201)**: `{ "status": "success", "data": { "id": "uuid", "username": "string", "email": "string" } }`

*   **`POST /auth/token`**
    *   **描述**: 用户登录，获取 JWT。
    *   **认证**: `Public`
    *   **请求体**: `{ "username": "string", "password": "string" }` (使用 form data)
    *   **成功响应 (200)**: `{ "access_token": "string", "token_type": "bearer" }`

##### **2. 用户 (Users)**

*   **`GET /users/me`**
    *   **描述**: 获取当前登录用户的信息。
    *   **认证**: `Required`
    *   **成功响应 (200)**: `data` 字段包含完整的用户对象，例如：`{ "id": "...", "username": "...", "email": "...", "profile_picture": "url", "current_level": {...}, "badges": [...] }`

*   **`PUT /users/me`**
    *   **描述**: 更新当前登录用户的信息。
    *   **认证**: `Required`
    *   **请求体**: `{ "username": "string" (可选), "profile_picture": "string" (可选) }`
    *   **成功响应 (200)**: `data` 字段返回更新后的用户对象。

##### **3. 等级、章节、徽章 (Public Data)**

*   **`GET /levels`**
    *   **描述**: 获取所有等级及其包含的章节。
    *   **认证**: `Public`
    *   **成功响应 (200)**: `data` 是一个等级数组，每个等级对象内嵌其章节数组。

*   **`GET /badges`**
    *   **描述**: 获取所有徽章的目录。
    *   **认证**: `Public`
    *   **成功响应 (200)**: `data` 是一个徽章对象数组。

*   **`GET /badges/{badge_id}`**
    *   **描述**: 获取单个徽章的详细信息，包括获得该徽章的学生列表。
    *   **认证**: `Public`
    *   **成功响应 (200)**: `data` 是一个徽章对象，内嵌一个 `earners` 学生数组。

*   **`GET /leaderboard`**
    *   **描述**: 获取学生徽章排行榜。
    *   **认证**: `Public`
    *   **成功响应 (200)**: `data` 是一个排序后的学生列表，每个对象包含学生信息和徽章总数。

##### **4. 管理员 (Admin)**

*   **`GET /admin/users`**
    *   **描述**: 获取所有用户列表（用于管理）。
    *   **认证**: `Required (Admin Only)`
    *   **成功响应 (200)**: `data` 是一个用户对象数组。

*   **`POST /admin/users/{user_id}/badges`**
    *   **描述**: 为指定用户授予一个徽章。
    *   **认证**: `Required (Admin Only)`
    *   **请求体**: `{ "badge_id": "uuid" }`
    *   **成功响应 (201)**: `data` 字段返回新创建的 `user_badge` 关联记录。