\# 医院预约挂号系统 - 自动化测试框架



\## 项目简介



本项目是一个基于 Pytest + Requests + Selenium 的自动化测试框架，针对医院预约挂号系统（宁波市第二医院）进行接口测试和 UI 测试。



测试覆盖：

\- 接口测试：用户登录、用户注册（共7个用例）

\- UI 测试：预约挂号完整流程，包含登录、选择科室、预约挂号（共1个用例）



\## 技术栈



\- Python 3.13

\- Pytest（测试框架）

\- Requests（HTTP接口测试）

\- Selenium（UI自动化测试）

\- Allure（测试报告）

\- webdriver-manager（ChromeDriver自动管理）



\## 项目结构



auto\_framework/

├── config/

│   └── settings.py          配置文件（环境地址、账号、超时时间）

├── common/

│   ├── api\_client.py        API客户端封装（Session、Token管理）

│   └── web\_driver.py        WebDriver封装（浏览器操作）

├── pages/

│   ├── login\_page.py        登录页面 Page Object

│   └── home\_page.py         首页 Page Object

├── test\_cases/

│   ├── test\_api/            接口测试用例

│   │   ├── test\_api\_login.py

│   │   └── test\_api\_register.py

│   └── test\_ui/             UI测试用例

│       ├── test\_appointment.py

│       └── \_test\_ui\_login.py

├── reports/                 测试报告目录

├── conftest.py              Pytest全局配置（fixture）

├── run.py                   测试运行入口

├── requirements.txt         项目依赖

└── README.md               项目说明



\## 快速开始



1\. 克隆项目

&#x20;  git clone https://github.com/你的用户名/auto\_framework.git

&#x20;  cd auto\_framework



2\. 安装依赖

&#x20;  pip install -r requirements.txt



3\. 运行测试

&#x20;  python run.py



4\. 查看 Allure 报告

&#x20;  allure serve reports/allure-results



\## 测试用例说明



接口测试：

\- test\_api\_login\_success：登录成功

\- test\_api\_login\_wrong\_password：密码错误登录失败

\- test\_api\_register\_success：注册成功

\- test\_api\_register\_username\_exists：用户名已存在

\- test\_api\_register\_username\_too\_short：用户名少于3位

\- test\_api\_register\_idcard\_already\_exists：身份证号已被注册

\- test\_api\_register\_password\_mismatch：密码与确认密码不一致



UI测试：

\- test\_book\_appointment\_success：完整预约流程（登录 -> 选择科室 -> 预约挂号）



\## 环境配置



修改 config/settings.py：

\- BASE\_URL：测试环境地址

\- DEFAULT\_USER：默认测试账号

\- DEFAULT\_PASSWORD：默认测试密码



\## 作者



\- 姓名：nengneng

\- 邮箱：2786457090@qq.com



\## 许可证



MIT

