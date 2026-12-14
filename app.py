import streamlit as st
import json
import random
from openai import OpenAI

# ==========================================
# 🛠️ 第一部分：基本设置
# ==========================================
API_KEY ="sk-a9c80e333c914a098f8bcebefc2a23ec"
BASE_URL = "https://api.deepseek.com"
client = OpenAI(api_key=API_KEY, base_url=BASE_URL)

# ==========================================
# 📚 第二部分：事件库（保留前两个板块的已有事件）
# ==========================================
EVENT_DATABASE = {
    "教务处": [
        {
            "description": "教授跳槽-隔壁某985院校想要高薪聘请你校经济学院某教授，这位教授曾在经济领域多个中外顶刊发表过论文，教学和科研能力很强，此时你该怎么办？",
            "option_a": "高薪挽留",
            "option_b": "拜拜就拜拜，下一个更乖"
        },
        {
            "description": "AI应用-教务处发现超过40%的学生用AI生成毕业论文，一部分教师希望全面禁用，另一部分希望教学生如何正确使用AI，你将如何处理？",
            "option_a": "全面禁用AI，严惩学术不端",
            "option_b": "出台AI使用规范，教学生正确使用"
        },
        {
            "description": "期末改革-为减轻学生压力，某教师提议将期末闭卷考试全部改为开卷，但有的教师认为这无法考察学生的学习结果和能力，现在引起了争论，你如何处理？",
            "option_a": "全面推行开卷，减轻学生压力",
            "option_b": "坚持闭卷，严抓考风考纪"
        },
        {
            "description": "网红老师-某老师上课只讲段子，有用的知识传授较少，导致期末评教系统学生评价两极分化，一部分学生认为该开除，另一部分喜欢幽默风格，你怎么处理？",
            "option_a": "顺应部分学生，开除该老师",
            "option_b": "力保该老师，要求整改课程内容"
        },
        {
            "description": "早八存废-学生在网上校长信箱发起万人请愿，要求取消线下早八，改为线上的但老师们集体抗议，认为这是懒惰的表现，你怎么处理？",
            "option_a": "取消线下早八，全面改线上",
            "option_b": "驳回请愿，坚持线下早八"
        },
        {
            "description": "是不是水课-许多学生反映某网课平台的课程大多都是刷课走流程，是浪费流量的形式主义水课，应该取消，但老师认为这些课程的内容很有意义，只要学生打开网站，或多或少都能学到知识，应该保留。你怎么处理？",
            "option_a": "取消这些刷课网课，整顿学风",
            "option_b": "保留课程，督促老师优化内容"
        },
    ],
    "后勤处": [
        {
            "description": "澡堂刷卡系统瘫痪-学校公共澡堂的刷卡机因过于老旧，经常断网，导致学生洗澡洗一半突然停水且扣费混乱，学生抱怨不断。后勤处说系统更新需要花费50万元，且全校学生在两个星期内不能在学校洗澡，你怎么处理？",
            "option_a": "立刻批50万更新，安排临时澡堂",
            "option_b": "暂缓更新，让学生克服两周的困难"
        },
        {
            "description": "宿舍改造-学生集体请愿，给6层高的宿舍楼安装电梯，但校宿舍楼改造难度大且耗费资金大，你怎么处理？",
            "option_a": "咬牙批钱，立刻动工装电梯",
            "option_b": "驳回请愿，建议学生多爬楼梯"
        },
        {
            "description": "快递站扩建-学校扩招导致快递驿站经常爆仓。驿站管理员希望扩建驿站，但资金和用地是难题。你怎么办？",
            "option_a": "学校出钱批地，扩建豪华驿站",
            "option_b": "让驿站老板自己想办法，学校不掏钱"
        },
        {
            "description": "校园内涝-多场暴雨让学校变成了“水上威尼斯”，师生集体要求改造学校排水系统，但需要花费大量资金且工程难度大，你怎么处理？",
            "option_a": "砸重金全面翻修地下排水系统",
            "option_b": "买几艘皮划艇，当作校园特色项目"
        },
        {
            "description": "收费系统更新-校园网收费系统更新之后，原本学生可以在网络平台充值，现在必须到线下自助机器进行充值。学校工程部解释为之前的网络平台充值卡bug的情况较多，所以取消了线上充值；但许多学生反馈线下充值必须在固定机器进行，非常不方便，学生代表向你反映这个问题，你怎么处理？",
            "option_a": "恢复线上充值，修复系统bug",
            "option_b": "保留线下充值，但增设自助机点位"
        },
        {
            "description": "食堂吃出“鼠头”-学生在食堂鲁菜中吃出一个酷似鼠头的异物，拍照发到校论坛后引发热烈讨论。食堂承包商坚称那是“鸭脖”，市场监管部门已经介入。你如何处理？",
            "option_a": "立刻辞退承包商，公开道歉赔偿",
            "option_b": "咬定是鸭脖，等官方检测结果"
        },
    ],
    "参加校企会议": [
        {
            "description": "奇葩捐款-一位大老板校友捐款500万元，要求在学校大门立一尊他的半身像。学生们觉得太俗，纷纷抗议，但财务部门反馈之前有部分院系申请换实验设备的资金，这500万确实能换一批较好的实验设备，提升科研能力，你怎么处理？",
            "option_a": "收下500万，立雕像并买实验设备",
            "option_b": "拒绝捐款，维护校园纯粹风气"
        },
        {
            "description": "商业开发-一位开发商看中你校附近一块空地，想建一条含酒吧、KTV等的商业街，他们许诺每年给学校50万租金，但老师们觉得这会给学校带来安全隐患，你怎么处理？",
            "option_a": "同意开发商业街，每年稳赚50万",
            "option_b": "拒绝开发商，保持校园周边清净"
        },
        {
            "description": "场地租借-某知名中学篮球队想租用你校篮球场进行训练，租金50万，但会占用你校篮球队一周的训练时间，而你校篮球队将在半个月后代表学校参加一项重要的大学生篮球联赛。你怎么处理？",
            "option_a": "租借球场赚取50万",
            "option_b": "拒绝租借，全力备战大学生联赛"
        },
        {
            "description": "天价赞助运动会-某网红运动饮料品牌愿意出100万赞助学校运动会，但要求开幕式上放置巨大的饮料广告牌，并且运动员在比赛中必须喝该饮料。体育老师觉得这过于商业化。你怎么处理？",
            "option_a": "接受100万赞助，商业化没问题",
            "option_b": "拒绝赞助，保持运动会纯粹"
        },
        {
            "description": "毕业生就业率造假-一家就业中介找上门，表示如果学校交20万服务费，他们可以帮忙把今年就业率从60%做到90%。你怎么决策？",
            "option_a": "交20万刷数据，保住面子",
            "option_b": "拒绝造假，公布真实就业率"
        },
        {
            "description": "校庆晚会请明星-学校70周年校庆在即，学生会建议花100万请当红明星来撑场面，但许多老校友认为不如把这个钱捐给贫困生做奖学金。你怎么处理？",
            "option_a": "花100万请明星，把校庆搞热闹",
            "option_b": "不请明星，把钱改成贫困生奖学金"
        },
    ],
    "校长信箱": [
        {
            "description": "流浪动物风波-近日，学校出现多起流浪狗致学生受伤事件。动物保护社团建议学校建造收容所统一管理，但受伤学生家长向校长信箱发送联名信，要求学校全面清理，你怎么处理？",
            "option_a": "拨款建立收容所，支持动保社团",
            "option_b": "全面清理流浪狗，保障学生安全"
        },
        {
            "description": "录取通知设计-今年新生录取通知书正在设计中，相关部门产生激烈冲突并向你反馈。部分人认为应该继续使用普通卡纸，契合节约理念；另一部分人则认为应采用精美立体镂空设计，增加网络曝光，利于宣传。你怎么处理？",
            "option_a": "采用精美立体镂空设计，利于宣传",
            "option_b": "采用普通卡纸，契合节约理念"
        },
        {
            "description": "社团招新-有几个濒临倒闭的娱乐类社团给你的电子邮箱投稿，称向校财务部申请约20万经费续命被拒。给予资金支持可以丰富校园活动，满足学生多样需求，但财务部认为这些社团对提升学校学术竞争力的作用不大。你怎么处理？",
            "option_a": "批给20万经费，保住学生社团",
            "option_b": "拒绝拨款，将资金投入学术科研"
        },
        {
            "description": "校游园会-某学院申请经费举办全校规模的游园会活动，并邀请其他学院一同参与，促进不同学院学生之间的交流。大多学院的师生表示支持，但财政部门向你反馈觉得浪费资金，没有意义。你怎么处理？",
            "option_a": "批准经费，大力支持学生交流",
            "option_b": "驳回申请，停止铺张浪费"
        },
        {
            "description": "偷外卖连环案-某宿舍楼门口外卖频频被偷，学生自发组织了抓贼小队蹲点，结果抓住的偷外卖贼竟是贫困生。学生联合向校长信箱投稿要求严惩，但他哭着说是因为太饿了，你怎么处理？",
            "option_a": "按校规处分，但帮他申请助学金",
            "option_b": "不处分，私下捐款帮他渡过难关"
        },
        {
            "description": "表白墙沦为战场-学校的匿名校园墙近期成为了部分学生人身攻击、造谣和引战的阵地，导致多个学生出现心理问题。校园墙运营商系校外平台，校方目前无权监管，但多个学生和家长联名致信要求学校严密整治，你怎么处理？",
            "option_a": "联合网信部门，严查造谣者",
            "option_b": "设立官方树洞，正面引导舆论"
        },
    ]
}
# ==========================================
# 🧠 第三部分：大模型提示词
# ==========================================
def get_system_prompt(school_name, persona, current_state, current_event, user_decision):
    return f"""
    你是一个硬核的大学模拟经营游戏引擎。
    当前学校名称：{school_name}。校长人设：{persona}。
    当前状态：资金{current_state['资金']}万，学术{current_state['学术']}，满意度{current_state['满意度']}，支持率{current_state['支持率']}。

    【当前事件】
    描述：{current_event['description']}
    选项A：{current_event['option_a']}
    选项B：{current_event['option_b']}

    【玩家的决策】
    {user_decision}

    【推演规则（必须严格遵守）】
    1. 如果玩家选择了“选项A”或“选项B”：请根据选项的内容合理推演后果。一般花钱保满意度/学术的行为，资金必须减少（-20到-50之间）。
    2. 如果玩家是自己输入的文本（自定义选项C）：你必须仔细阅读文本，自行判断语义。如果花钱则资金减少，如果压榨老师则支持率下降，如果取消早八则满意度上升。
    
    【输出要求】
    写一段生动的反馈文字。并严格返回如下纯JSON格式（不要任何废话）：
    {{
        "feedback": "校长，您的决定引发了各方反应...",
        "change_funds": -50,
        "change_academic": 5,
        "change_satisfaction": 10,
        "change_support": -5
    }}
    """

# ==========================================
# 🎮 第四部分：初始化全局状态（增加了记忆本）
# ==========================================
if "step" not in st.session_state:
    st.session_state.step = 0  
if "state" not in st.session_state:
    st.session_state.state = {"资金": 1000, "学术": 75, "满意度": 80, "支持率": 80}
if "school_info" not in st.session_state:
    st.session_state.school_info = {"name": "某不知名一本大学", "persona": "圆滑世故的端水大师"}
if "current_event" not in st.session_state:
    st.session_state.current_event = None
if "used_events" not in st.session_state:
    st.session_state.used_events = [] # 记录玩过的事件描述

# ==========================================
# 🖥️ 第五部分：页面渲染
# ==========================================
# --- 页面 0：游戏封面 ---
if st.session_state.step == 0:
    bg_image_url = "https://pic.rmb.bdstatic.com/bjh/cms/250828/c6c251e39b3475964e258d12f65e2514_1756342720.2738_582.jpeg"
    page_bg_img = f"""
    <style>
    .stApp {{ background-image: url("{bg_image_url}"); background-size: cover; background-position: center; }}
    .title-card {{ background-color: rgba(255, 255, 255, 0.85); padding: 50px; border-radius: 20px; text-align: center; margin-top: 100px; box-shadow: 0 4px 15px rgba(0,0,0,0.3); }}
    </style>
    """
    st.markdown(page_bg_img, unsafe_allow_html=True)
    col1, col2, col3 = st.columns([1, 2, 1])
    with col2:
        st.markdown("""
            <div class="title-card">
                <h1>🏫 AI驱动的大学沙盘</h1>
                <h3 style="color: gray;">大模型驱动的校长模拟器</h3>
            </div>
        """, unsafe_allow_html=True)
        st.write("") 
        if st.button("点击继续，进入游戏 ➡️", use_container_width=True):
            st.session_state.step = 1
            st.rerun()

# --- 页面 1：角色设定（浅色档案风） ---
elif st.session_state.step == 1:
    # 🎨 浅色档案卡 CSS 魔法
    st.markdown("""
    <style>
    /* 档案页整体背景，极浅的暖灰/米白 */
    .stApp {
        background-color: #f7f6f2;
    }
    /* 档案卡片主容器 */
    .archive-card {
        background-color: #ffffff;
        border: 1px solid #e2e0d8;
        border-radius: 14px;
        padding: 30px 40px;
        box-shadow: 0 6px 18px rgba(0, 0, 0, 0.04);
        margin-bottom: 20px;
    }
    /* 档案袋顶部装饰条 */
    .archive-header {
        border-bottom: 2px dashed #d8d4c8;
        padding-bottom: 15px;
        margin-bottom: 25px;
        display: flex;
        align-items: center;
        gap: 15px;
    }
    .archive-title {
        font-size: 26px;
        font-weight: 700;
        color: #3a3a3a;
        margin: 0;
    }
    .archive-tag {
        background-color: #eef2f7;
        color: #5a6d82;
        padding: 4px 10px;
        border-radius: 6px;
        font-size: 13px;
        font-weight: 500;
    }
    /* 头像与姓名区 */
    .avatar-zone {
        display: flex;
        flex-direction: column;
        align-items: center;
        padding: 10px 0 20px 0;
    }
    .avatar-caption {
        font-size: 13px;
        color: #9a9a9a;
        margin-top: 8px;
        letter-spacing: 1px;
    }
    </style>
    """, unsafe_allow_html=True)

    # 用两列做一个类似档案袋左侧目录、右侧信息的内容布局
    col_side, col_main = st.columns([1, 3])
    
    with col_side:
        # 左侧小档案标签
        st.markdown("""
        <div style="background:#f0eee9; padding:18px; border-radius:10px; border-left:4px solid #c9c3b4; color:#5a5a5a; font-size:14px; line-height:2;">
            📁 <b>校长人事档案</b><br>
            ──────────<br>
            编号：No.001<br>
            密级：内部保密<br>
            状态：待上任
        </div>
        """, unsafe_allow_html=True)

    with col_main:
        # 主卡片：包含标题、头像、输入表单
        st.markdown("""
        <div class="archive-card">
            <div class="archive-header">
                <span class="archive-title">📝 创建你的校长档案</span>
                <span class="archive-tag">档案建立中</span>
            </div>
            <div class="avatar-zone">
                <div style="font-size: 76px; line-height: 1;">👨‍💼</div>
                <div class="avatar-caption">你的专属校长形象</div>
            </div>
        """, unsafe_allow_html=True)

        st.write("请设定你的学校和校长人设，这将影响大模型的推演风格：")
        school_name = st.text_input("请输入学校名称：", "中央皇家理工大学")
        
        persona = st.selectbox(
            "请选择你的校长人设：",
            ["雷厉风行的改革派", "圆滑世故的端水大师", "一心向学的学术泰斗", "极致抠门的守财奴"]
        )

        st.markdown("<hr style='border:1px dashed #e0ddd5; margin: 20px 0;'>", unsafe_allow_html=True)
        
        st.subheader("初始资源确认")
        st.info("根据教育局最新批示，您接手时的学校家底如下（不可修改）：")
        
        col1, col2 = st.columns(2)
        with col1:
            st.write("💰 **初始资金**：1000 (万)")
            st.write("🎓 **学术竞争力**：75")
        with col2:
            st.write("😊 **学生满意度**：80")
            st.write("👨‍🏫 **教师职工支持率**：80")

        if st.button("走马上任 🚀", type="primary", use_container_width=True):
            st.session_state.school_info["name"] = school_name
            st.session_state.school_info["persona"] = persona
            st.session_state.state = {"资金": 1000, "学术": 75, "满意度": 80, "支持率": 80}
            st.session_state.used_events = []
            st.session_state.step = 2
            st.rerun()

        st.markdown("</div>", unsafe_allow_html=True)
# --- 页面 2：游戏主界面 ---
elif st.session_state.step == 2:
    # 🎨 现代政务沙盘风格 CSS
    st.markdown("""
    <style>
    .stApp { background: linear-gradient(135deg, #f5f7fa 0%, #eef2f6 100%); }
    .office-header {
        background: #ffffff; border-left: 6px solid #4a7c9b; padding: 18px 25px;
        border-radius: 8px; box-shadow: 0 2px 10px rgba(0,0,0,0.03); margin-bottom: 25px;
    }
    .office-header h2 { margin: 0; color: #2c3e50; font-size: 26px; letter-spacing: 1px; }
    .office-header p { margin: 6px 0 0 0; color: #7f8c8d; font-size: 14px; }
    div.stButton > button {
        background-color: #ffffff; border: 1px solid #dce4ec; border-radius: 10px;
        padding: 15px 10px; color: #34495e; font-weight: 600;
        box-shadow: 0 2px 5px rgba(0,0,0,0.02); transition: all 0.2s ease; width: 100%;
    }
    div.stButton > button:hover {
        border-color: #4a7c9b; color: #4a7c9b;
        box-shadow: 0 5px 15px rgba(74,124,155,0.15); transform: translateY(-2px);
    }
    section[data-testid="stSidebar"] {
        background-color: rgba(255,255,255,0.85); border-right: 1px solid #e6ebf1;
    }
    </style>
    """, unsafe_allow_html=True)
    if "current_dept" not in st.session_state:
        st.session_state.current_dept = None
    if "last_result" not in st.session_state:
        st.session_state.last_result = None
    if "game_over" not in st.session_state:
        st.session_state.game_over = False

    with st.sidebar:
    # 🎨 侧边栏专属样式
        st.markdown("""
        <style>
        /* 侧边栏学校信息卡 */
        .side-school-card {
            background: linear-gradient(135deg, #eef4fa 0%, #e4edf7 100%);
            padding: 15px;
            border-radius: 10px;
            border: 1px solid #d0dfee;
            margin-bottom: 15px;
        }
        .side-school-card h4 {
            margin: 0 0 6px 0;
            color: #2c3e50;
            font-size: 17px;
        }
        .side-persona-tag {
            display: inline-block;
            background: #ffffff;
            color: #4a7c9b;
            font-size: 12px;
            padding: 3px 8px;
            border-radius: 6px;
            border: 1px solid #c9dceb;
            font-weight: 600;
        }
        /* 侧边栏数值卡片 */
        .metric-card {
            background: #ffffff;
            border: 1px solid #e6ebf1;
            border-radius: 8px;
            padding: 12px 15px;
            margin-bottom: 10px;
            box-shadow: 0 2px 4px rgba(0,0,0,0.02);
        }
        .metric-label {
            font-size: 13px;
            color: #7f8c8d;
            margin-bottom: 4px;
        }
        .metric-value {
            font-size: 22px;
            font-weight: 700;
            color: #2c3e50;
        }
        </style>
        """, unsafe_allow_html=True)

        # 顶部学校卡片
        st.markdown(f"""
        <div class="side-school-card">
            <h4>🏫 {st.session_state.school_info["name"]}</h4>
            <span class="side-persona-tag">👤 {st.session_state.school_info["persona"]}</span>
        </div>
        """, unsafe_allow_html=True)

        st.markdown("##### 📊 学校状态面板")
        
        # 四项指标卡片
        st.markdown(f"""
        <div class="metric-card">
            <div class="metric-label">💰 资金 (万元)</div>
            <div class="metric-value">{st.session_state.state["资金"]}</div>
        </div>
        <div class="metric-card">
            <div class="metric-label">🎓 学术竞争力</div>
            <div class="metric-value">{st.session_state.state["学术"]}</div>
        </div>
        <div class="metric-card">
            <div class="metric-label">😊 学生满意度</div>
            <div class="metric-value">{st.session_state.state["满意度"]}</div>
        </div>
        <div class="metric-card">
            <div class="metric-label">👨‍🏫 教师职工支持率</div>
            <div class="metric-value">{st.session_state.state["支持率"]}</div>
        </div>
        """, unsafe_allow_html=True)
        
        if st.session_state.current_dept:
            if st.button("🔙 结束视察，返回办公室", use_container_width=True):
                st.session_state.current_dept = None
                st.session_state.current_event = None
                st.session_state.last_result = None 
                st.rerun()
                
        if st.button("🔄 重开一局"):
            st.session_state.step = 0
            st.session_state.state = {"资金": 1000, "学术": 75, "满意度": 80, "支持率": 80}
            st.session_state.current_event = None
            st.session_state.current_dept = None
            st.session_state.last_result = None
            st.session_state.used_events = []
            st.session_state.game_over = False
            st.rerun()

    st.markdown("""
    <div class="office-header">
        <h2>🏢 校长办公室 · 决策中枢</h2>
        <p>请选择您要巡视的部门，AI 沙盘引擎将为您生成突发事件并推演后果</p >
    </div>
    """, unsafe_allow_html=True)
    
    # 🌟 核心去重函数（必须定义在这里，前后都能调用）
    def get_unique_event(dept_name):
        all_events = EVENT_DATABASE[dept_name]
        used_descs = [e['description'] for e in st.session_state.used_events]
        available = [e for e in all_events if e['description'] not in used_descs]
        if available:
            evt = random.choice(available)
            st.session_state.used_events.append(evt)
            return evt
        return None

    if not st.session_state.current_dept:
        st.write("请选择你要巡视的部门，大模型将为你生成突发事件：")
        col1, col2, col3, col4 = st.columns(4)
        
        if col1.button("🎓 去教务处"):
            st.session_state.current_dept = "教务处"
            evt = get_unique_event("教务处")
            if evt: st.session_state.current_event = evt
            else: st.warning("教务处的事件已被您处理完毕，暂无新事件。")
            st.rerun()
            
        if col2.button("🍜 去后勤处"):
            st.session_state.current_dept = "后勤处"
            evt = get_unique_event("后勤处")
            if evt: st.session_state.current_event = evt
            else: st.warning("后勤处的事件已被您处理完毕，暂无新事件。")
            st.rerun()
            
        if col3.button("💰 参加校企会议"):
            st.session_state.current_dept = "参加校企会议"
            evt = get_unique_event("参加校企会议")
            if evt: st.session_state.current_event = evt
            else: st.warning("校企会议的事件已被您处理完毕，暂无新事件。")
            st.rerun()
            
        if col4.button("📮 校长信箱"):
            st.session_state.current_dept = "校长信箱"
            evt = get_unique_event("校长信箱")
            if evt: st.session_state.current_event = evt
            else: st.warning("校长信箱的事件已被您处理完毕，暂无新事件。")
    else:
        st.info(f"📍 正在视察：**{st.session_state.current_dept}**")
    
        # 1. 如果有处理结果，先展示结果
        if st.session_state.last_result:
            res = st.session_state.last_result
            if st.session_state.game_over:
                st.error("💥 **校长被免职了！**\n\n由于您的某项核心指标崩溃，教育局连夜将您接走，您的校长生涯就此终结！")
                if st.button("🔄 重新开始游戏", type="primary", use_container_width=True):
                    st.session_state.step = 0
                    st.session_state.state = {"资金": 1000, "学术": 75, "满意度": 80, "支持率": 80}
                    st.session_state.used_events = []
                    st.session_state.last_result = None
                    st.session_state.game_over = False
                    st.rerun()
                st.stop()
            
            st.success(res.get("feedback", "处理完毕。"))
            c_funds = res.get("change_funds", 0)
            c_academic = res.get("change_academic", 0)
            c_sat = res.get("change_satisfaction", 0)
            c_sup = res.get("change_support", 0)
            
            toast_msg = ""
            if c_funds != 0: toast_msg += f"资金 {c_funds:+} 万 | "
            if c_academic != 0: toast_msg += f"学术 {c_academic:+} | "
            if c_sat != 0: toast_msg += f"满意度 {c_sat:+} | "
            if c_sup != 0: toast_msg += f"支持率 {c_sup:+}"
            
            if toast_msg:
                st.markdown(f"<h3 style='text-align: center; color: #ff4b4b; background-color: #ffe6e6; padding: 20px; border-radius: 10px;'>📊 数值变动：{toast_msg.strip(' | ')}</h3>", unsafe_allow_html=True)
            
            if c_funds > 20 or c_academic > 10: 
                st.balloons() 
            elif c_funds < -20 or c_sup < -10: 
                st.snow() 
            
            st.write("---")
            if st.button("✅ 处理完毕，继续巡视", type="primary", use_container_width=True):
                st.session_state.last_result = None 
                evt = get_unique_event(st.session_state.current_dept)
                if evt: st.session_state.current_event = evt
                else: st.session_state.current_event = None
                st.rerun() 
        
        # 2. 如果没有结果，展示当前事件或判断是否抽空
        else:
            if not st.session_state.current_event:
                st.warning("🎉 恭喜校长，该部门的所有事件已处理完毕！请前往其他部门视察。")
                if st.button("返回大厅"):
                    st.session_state.current_dept = None
                    st.rerun()
            else:
                event = st.session_state.current_event
                st.warning(f"🔔 **突发事件**：{event['description']}")
                st.write("### 请做出你的决策：")
                
                col_a, col_b = st.columns(2)
                chosen_decision = None
                
                with col_a:
                    if st.button(f"🅰️ {event['option_a']}", use_container_width=True):
                        chosen_decision = f"玩家选择了选项A：{event['option_a']}"
                with col_b:
                    if st.button(f"🅱️ {event['option_b']}", use_container_width=True):
                        chosen_decision = f"玩家选择了选项B：{event['option_b']}"
                
                st.write("---")
                st.write("💡 **或者，校长您有自己的想法？（选项C）**")
                custom_input = st.text_input("请在此输入您的自定义处理方案：")
                
                if st.button("提交自定义决策", type="primary") and custom_input:
                    chosen_decision = f"玩家自定义决策：{custom_input}"
                    
                if chosen_decision:
                    with st.spinner("副校长正在紧急推演各方反应..."):
                        prompt = get_system_prompt(
                            st.session_state.school_info["name"], 
                            st.session_state.school_info["persona"], 
                            st.session_state.state, event, chosen_decision
                        )
                        try:
                            response = client.chat.completions.create(
                                model="deepseek-chat",
                                messages=[{"role": "system", "content": prompt}, {"role": "user", "content": chosen_decision}],
                                response_format={ "type": "json_object" }
                            )
                            res = json.loads(response.choices[0].message.content)
                            st.session_state.last_result = res
                            
                            st.session_state.state["资金"] += res.get("change_funds", 0)
                            st.session_state.state["学术"] += res.get("change_academic", 0)
                            st.session_state.state["满意度"] += res.get("change_satisfaction", 0)
                            st.session_state.state["支持率"] += res.get("change_support", 0)
                            
                            if any(v <= 0 for v in st.session_state.state.values()):
                                st.session_state.game_over = True
                            st.rerun() 
                        except Exception as e:
                            st.error(f"AI 回复格式有误，请重试。错误信息：{e}")      
