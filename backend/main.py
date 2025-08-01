from fastapi import FastAPI, HTTPException, Depends
from fastapi.middleware.cors import CORSMiddleware
from fastapi.security import HTTPBearer
from pydantic import BaseModel
from typing import List, Optional
import uvicorn
from datetime import datetime
import json

app = FastAPI(
    title="퀀트AI API",
    description="AI 기반 금융 분석 및 포트폴리오 관리 플랫폼",
    version="1.0.0"
)

# CORS 설정
app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:3000", "http://localhost:3001"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# 보안
security = HTTPBearer()

# 데이터 모델
class StockData(BaseModel):
    symbol: str
    name: str
    price: float
    change: float
    change_percent: float
    volume: int
    market_cap: float
    timestamp: datetime

class PortfolioItem(BaseModel):
    symbol: str
    quantity: int
    avg_price: float
    current_price: float
    total_value: float
    profit_loss: float
    profit_loss_percent: float

class Portfolio(BaseModel):
    user_id: str
    items: List[PortfolioItem]
    total_value: float
    total_profit_loss: float
    total_profit_loss_percent: float

class AIAnalysis(BaseModel):
    analyst_1_report: str
    analyst_2_report: str
    analyst_3_report: str
    trader_recommendation: str
    risk_manager_1_opinion: str
    risk_manager_2_opinion: str
    risk_manager_3_opinion: str
    final_conclusion: str
    risk_adjusted_recommendation: str
    timestamp: datetime

# 샘플 데이터
sample_stocks = [
    {
        "symbol": "AAPL",
        "name": "Apple Inc.",
        "price": 150.25,
        "change": 2.15,
        "change_percent": 1.45,
        "volume": 45000000,
        "market_cap": 2500000000000,
        "timestamp": datetime.now()
    },
    {
        "symbol": "MSFT",
        "name": "Microsoft Corporation",
        "price": 320.45,
        "change": 5.30,
        "change_percent": 1.68,
        "volume": 35000000,
        "market_cap": 2400000000000,
        "timestamp": datetime.now()
    },
    {
        "symbol": "TSLA",
        "name": "Tesla, Inc.",
        "price": 245.80,
        "change": -8.20,
        "change_percent": -3.23,
        "volume": 55000000,
        "market_cap": 780000000000,
        "timestamp": datetime.now()
    }
]

sample_portfolio = {
    "user_id": "user123",
    "total_assets": 10520000,
    "total_profit": 520000,
    "total_profit_rate": 5.2,
    "cash_balance": 1200000,
    "items": [
        {
            "name": "삼성전자",
            "quantity": 100,
            "avg_price": 71000,
            "current_price": 81000,
            "profit_rate": 14.1,
            "profit": 1000000,
            "sector": "전자"
        },
        {
            "name": "NAVER",
            "quantity": 50,
            "avg_price": 280000,
            "current_price": 320000,
            "profit_rate": 14.3,
            "profit": 2000000,
            "sector": "IT"
        },
        {
            "name": "카카오",
            "quantity": 80,
            "avg_price": 55000,
            "current_price": 48000,
            "profit_rate": -12.7,
            "profit": -560000,
            "sector": "IT"
        },
        {
            "name": "LG에너지솔루션",
            "quantity": 30,
            "avg_price": 380000,
            "current_price": 425000,
            "profit_rate": 11.8,
            "profit": 1350000,
            "sector": "화학"
        }
    ],
    "asset_allocation": [
        {"category": "국내주식", "percentage": 60, "color": "#2ecc71"},
        {"category": "해외주식", "percentage": 25, "color": "#3498db"},
        {"category": "현금", "percentage": 15, "color": "#f39c12"}
    ],
    "performance": {
        "daily": 1.2,
        "weekly": 3.8,
        "monthly": 5.2,
        "benchmark": 2.1
    },
    "risk_score": 75,
    "dividends": [
        {"stock": "삼성전자", "amount": 50000, "date": "2024-01-15"},
        {"stock": "NAVER", "amount": 25000, "date": "2024-01-20"}
    ]
}

sample_ai_analysis = {
    "headline": {
        "title": "국내 반도체 섹터 비중 확대 제안",
        "summary": "미국 금리 동결과 반도체 수요 회복으로 인한 국내 반도체 섹터 투자 기회 포착. 삼성전자, SK하이닉스 중심의 포트폴리오 재구성 권장",
        "keywords": ["#반도체", "#금리동결", "#ETF비중확대", "#수요회복"]
    },
    "analysts": [
        {
            "id": "A",
            "name": "김경제",
            "role": "거시경제 애널리스트",
            "avatar": "💰",
            "color": "#2ecc71",
            "opinion": "미국 금리 동결 → 리스크 자산 선호 증가",
            "details": "미국 연준의 금리 동결 결정으로 글로벌 유동성이 개선되어 신흥국 자산에 대한 투자 선호도가 높아질 것으로 예상됩니다."
        },
        {
            "id": "B",
            "name": "박기술",
            "role": "기술적 분석 애널리스트",
            "avatar": "📊",
            "color": "#3498db",
            "opinion": "삼성전자 이평선 골든크로스 발생",
            "details": "삼성전자의 20일 이동평균선이 60일 이동평균선을 상향 돌파하는 골든크로스가 발생했습니다."
        },
        {
            "id": "C",
            "name": "이섹터",
            "role": "섹터/기업 분석 애널리스트",
            "avatar": "🏭",
            "color": "#e74c3c",
            "opinion": "2차전지, 실적 반등 기대... LG에너지비중 확대 제안",
            "details": "전기차 시장의 성장과 함께 2차전지 수요가 급증하고 있습니다."
        }
    ],
    "trader": {
        "strategy": "전체 리포트를 바탕으로 한 포트폴리오 구성/리밸런싱 제안",
        "recommendations": [
            {"category": "반도체 ETF", "action": "20% 확대", "reason": "수요 회복 및 기술적 상승 신호"},
            {"category": "IT 대형주", "action": "유지", "reason": "안정적 성장 기대"},
            {"category": "2차전지 중소형주", "action": "신규 편입", "reason": "섹터 성장성 및 실적 개선"}
        ],
        "expectedReturn": 8.5,
        "riskIndex": 65
    },
    "riskManagers": [
        {
            "id": "A",
            "name": "최리스크",
            "role": "리스크 관리자 A",
            "opinion": "반도체 과도 집중 우려",
            "risk": "medium",
            "details": "현재 제안된 포트폴리오에서 반도체 섹터 비중이 40%를 초과하여 과도한 집중 위험이 있습니다."
        },
        {
            "id": "B",
            "name": "정분산",
            "role": "리스크 관리자 B",
            "opinion": "섹터 분산을 위해 헬스케어 비중 소폭 제안",
            "risk": "low",
            "details": "안정적인 헬스케어 섹터 추가를 통해 포트폴리오의 안정성을 높일 수 있습니다."
        },
        {
            "id": "C",
            "name": "박현금",
            "role": "리스크 관리자 C",
            "opinion": "단기 금리 인상 리스크 대비 현금 비중 확대",
            "risk": "medium",
            "details": "향후 금리 인상 가능성을 고려하여 현금 비중을 10%에서 15%로 확대하는 것이 안전합니다."
        }
    ],
    "finalRecommendation": {
        "summary": "리포트 → 트레이더 제안 → 리스크 관리자 피드백을 반영한 조정된 결론",
        "adjustments": [
            {"item": "반도체 ETF", "original": "20% 확대", "adjusted": "15% 확대", "reason": "리스크 관리자 의견 반영"},
            {"item": "현금 비중", "original": "10%", "adjusted": "15% 확대", "reason": "유동성 확보"},
            {"item": "2차전지", "original": "개별 종목", "adjusted": "ETF 편입", "reason": "리스크 분산"}
        ],
        "expectedReturn": 7.2,
        "riskIndex": 58
    },
    "timestamp": datetime.now()
}

# API 엔드포인트
@app.get("/")
async def root():
    return {"message": "퀀트AI API에 오신 것을 환영합니다!", "version": "1.0.0"}

@app.get("/api/stocks", response_model=List[StockData])
async def get_stocks():
    """실시간 주가 데이터 조회"""
    return sample_stocks

@app.get("/api/stocks/{symbol}", response_model=StockData)
async def get_stock(symbol: str):
    """특정 주식의 실시간 데이터 조회"""
    for stock in sample_stocks:
        if stock["symbol"] == symbol.upper():
            return stock
    raise HTTPException(status_code=404, detail="주식을 찾을 수 없습니다")

@app.get("/api/portfolio/{user_id}")
async def get_portfolio(user_id: str):
    """사용자 포트폴리오 조회"""
    if user_id == "user123":
        return sample_portfolio
    raise HTTPException(status_code=404, detail="포트폴리오를 찾을 수 없습니다")

@app.get("/api/portfolio/{user_id}/summary")
async def get_portfolio_summary(user_id: str):
    """포트폴리오 요약 정보"""
    if user_id == "user123":
        return {
            "total_assets": sample_portfolio["total_assets"],
            "total_profit": sample_portfolio["total_profit"],
            "total_profit_rate": sample_portfolio["total_profit_rate"],
            "cash_balance": sample_portfolio["cash_balance"],
            "holdings_count": len(sample_portfolio["items"])
        }
    raise HTTPException(status_code=404, detail="포트폴리오를 찾을 수 없습니다")

@app.get("/api/portfolio/{user_id}/performance")
async def get_portfolio_performance(user_id: str):
    """포트폴리오 성과 데이터"""
    if user_id == "user123":
        return sample_portfolio["performance"]
    raise HTTPException(status_code=404, detail="포트폴리오를 찾을 수 없습니다")

@app.get("/api/portfolio/{user_id}/risk-analysis")
async def get_portfolio_risk_analysis(user_id: str):
    """포트폴리오 리스크 분석"""
    if user_id == "user123":
        return {
            "risk_score": sample_portfolio["risk_score"],
            "asset_allocation": sample_portfolio["asset_allocation"],
            "sector_concentration": {
                "IT": 40,
                "전자": 35,
                "화학": 25
            },
            "recommendations": [
                "IT 섹터 과다 집중으로 인한 리스크가 있습니다",
                "섹터 다각화를 위해 일부 매도 고려해보세요",
                "금융주 추가 매수로 포트폴리오 균형을 맞춰보세요"
            ]
        }
    raise HTTPException(status_code=404, detail="포트폴리오를 찾을 수 없습니다")

@app.get("/api/ai-analysis/{symbol}")
async def get_ai_analysis(symbol: str):
    """AI 분석 결과 조회"""
    return sample_ai_analysis

@app.get("/api/ai-agent/daily-report")
async def get_daily_ai_report():
    """일일 AI 리포트 조회"""
    return {
        "date": datetime.now().strftime("%Y-%m-%d"),
        "market_summary": "오늘의 시장은 반도체 섹터 중심의 상승세를 보였습니다.",
        "key_insights": [
            "미국 금리 동결로 인한 리스크 자산 선호 증가",
            "반도체 수요 회복 기대감 확산",
            "2차전지 섹터 실적 개선 전망"
        ],
        "recommendations": [
            "반도체 ETF 비중 확대 고려",
            "2차전지 관련 종목 관심",
            "현금 비중 적정 수준 유지"
        ]
    }

@app.post("/api/ai-agent/feedback")
async def submit_ai_feedback(feedback: dict):
    """AI 분석에 대한 사용자 피드백 제출"""
    return {
        "status": "success",
        "message": "피드백이 성공적으로 제출되었습니다.",
        "feedback_id": f"fb_{datetime.now().timestamp()}"
    }

# 홈 화면 데이터 API
@app.get("/api/home/market-overview")
async def get_market_overview():
    """시장 개요 데이터"""
    return {
        "markets": [
            {"name": "KOSPI", "value": "2,654.23", "change": -0.84, "changeValue": "-22.45"},
            {"name": "KOSDAQ", "value": "847.12", "change": 1.23, "changeValue": "+10.32"},
            {"name": "NASDAQ", "value": "14,123.54", "change": 0.45, "changeValue": "+63.21"},
            {"name": "S&P 500", "value": "4,567.89", "change": -0.12, "changeValue": "-5.43"},
            {"name": "USD/KRW", "value": "1,320.50", "change": 0.25, "changeValue": "+3.30"},
            {"name": "금", "value": "2,045.80", "change": 1.15, "changeValue": "+23.20"}
        ]
    }

@app.get("/api/home/watchlist")
async def get_watchlist():
    """관심 종목 데이터"""
    return {
        "stocks": [
            {"name": "삼성전자", "price": "82,000", "change": -1.2, "changeValue": "-1,000"},
            {"name": "NAVER", "price": "150,000", "change": 2.3, "changeValue": "+3,400"},
            {"name": "카카오", "price": "45,200", "change": -0.8, "changeValue": "-360"},
            {"name": "LG에너지솔루션", "price": "425,000", "change": 1.5, "changeValue": "+6,300"}
        ]
    }

@app.get("/api/home/hot-stocks")
async def get_hot_stocks():
    """급등주 데이터"""
    return {
        "stocks": [
            {"rank": 1, "name": "셀트리온헬스케어", "price": "15,800", "change": 12.5, "reason": "신약 승인 기대감"},
            {"rank": 2, "name": "에코프로", "price": "245,000", "change": 8.7, "reason": "배터리 수요 증가"},
            {"rank": 3, "name": "LG화학", "price": "485,000", "change": 6.2, "reason": "실적 개선 전망"},
            {"rank": 4, "name": "SK하이닉스", "price": "125,000", "change": 4.8, "reason": "메모리 반도체 회복"},
            {"rank": 5, "name": "현대차", "price": "185,000", "change": 3.9, "reason": "전기차 판매 호조"}
        ]
    }

@app.get("/api/home/news")
async def get_news():
    """뉴스 데이터"""
    return {
        "news": [
            {
                "title": "미국 연준, 금리 동결 결정... 인플레이션 완화 신호",
                "summary": "미국 연방준비제도가 기준금리를 현재 수준으로 동결하기로 결정했다. 이는 인플레이션이 완화되고 있다는 신호로 해석된다.",
                "time": "2시간 전"
            },
            {
                "title": "삼성전자, 2분기 실적 예상치 상회... 메모리 반도체 회복세",
                "summary": "삼성전자가 발표한 2분기 실적이 시장 예상치를 상회했다. 메모리 반도체 시장의 회복세가 주요 원인으로 분석된다.",
                "time": "4시간 전"
            },
            {
                "title": "중국 경제 회복 신호... 제조업 PMI 상승",
                "summary": "중국의 제조업 구매관리자지수(PMI)가 상승세를 보이며 경제 회복 신호를 보이고 있다.",
                "time": "6시간 전"
            }
        ]
    }

@app.get("/api/home/ai-recommendations")
async def get_ai_recommendations():
    """AI 추천 데이터"""
    return {
        "recommendations": [
            {
                "title": "미국 금리 인상 수혜주 추천",
                "description": "최근 미국 연준의 금리 정책 변화를 고려할 때, 금리 상승 환경에서 수익성이 개선될 것으로 예상되는 종목들을 추천합니다.",
                "stocks": ["KB금융", "신한지주", "SK이노베이션", "GS칼텍스"]
            }
        ]
    }

@app.post("/api/portfolio/{user_id}/add")
async def add_to_portfolio(user_id: str, item: PortfolioItem):
    """포트폴리오에 주식 추가"""
    return {"message": f"{item.symbol} 주식이 포트폴리오에 추가되었습니다", "item": item}

@app.delete("/api/portfolio/{user_id}/{symbol}")
async def remove_from_portfolio(user_id: str, symbol: str):
    """포트폴리오에서 주식 제거"""
    return {"message": f"{symbol} 주식이 포트폴리오에서 제거되었습니다"}

# 챗봇 관련 API
@app.post("/api/chatbot/message")
async def send_chatbot_message(message: dict):
    """챗봇 메시지 처리"""
    user_message = message.get("message", "")
    
    # 간단한 응답 로직 (실제로는 AI 모델 연결)
    responses = {
        "주식 추천": "현재 시장 상황을 분석한 결과, AAPL, MSFT, GOOGL을 추천드립니다.",
        "포트폴리오": "현재 포트폴리오는 안정적으로 구성되어 있습니다.",
        "투자 전략": "분산 투자와 장기 관점을 유지하는 것이 중요합니다.",
        "리스크": "정기적인 리밸런싱으로 리스크를 관리하세요."
    }
    
    for key, response in responses.items():
        if key in user_message:
            return {"response": response}
    
    return {"response": "죄송합니다. 질문을 정확히 이해하지 못했습니다."}

# 프로필 관련 API
@app.get("/api/profile/{user_id}")
async def get_user_profile(user_id: str):
    """사용자 프로필 조회"""
    if user_id == "user123":
        return {
            "name": "김투자",
            "email": "investor@example.com",
            "join_date": "2023-01-15",
            "membership": "premium",
            "investment_style": "conservative",
            "total_assets": 15200000,
            "total_profit": 1200000,
            "profit_rate": 8.5,
            "recent_profit": 250000,
            "ai_analysis": {
                "style": "보수형",
                "risk_level": "low",
                "performance": "+2.1%",
                "feedback": "최근 1개월간 시장 대비 수익률 우위",
                "improvements": ["섹터 다각화 부족", "현금 비중 확대 필요"]
            },
            "goals": [
                {
                    "title": "1년 내 2천만원 만들기",
                    "target": 20000000,
                    "current": 15200000,
                    "percentage": 76
                }
            ],
            "achievements": ["리스크관리왕", "다변화고수", "꾸준한투자자"],
            "notifications": {
                "news": True,
                "portfolio": True,
                "ai_recommendations": True,
                "market_alerts": False
            }
        }
    raise HTTPException(status_code=404, detail="사용자를 찾을 수 없습니다")

@app.get("/api/profile/{user_id}/ai-recommendations")
async def get_user_ai_recommendations(user_id: str):
    """사용자 AI 추천 내역"""
    if user_id == "user123":
        return [
            {"date": "2024-01-20", "title": "반도체 ETF 비중 확대", "status": "수락"},
            {"date": "2024-01-18", "title": "2차전지 종목 추가", "status": "검토중"},
            {"date": "2024-01-15", "title": "IT 섹터 리밸런싱", "status": "거부"}
        ]
    raise HTTPException(status_code=404, detail="사용자를 찾을 수 없습니다")

@app.get("/api/profile/{user_id}/recent-trades")
async def get_user_recent_trades(user_id: str):
    """사용자 최근 매매 이력"""
    if user_id == "user123":
        return [
            {"date": "2024-01-20", "action": "매수", "stock": "삼성전자", "quantity": 10, "price": 81000},
            {"date": "2024-01-18", "action": "매도", "stock": "카카오", "quantity": 5, "price": 48000},
            {"date": "2024-01-15", "action": "매수", "stock": "NAVER", "quantity": 3, "price": 320000}
        ]
    raise HTTPException(status_code=404, detail="사용자를 찾을 수 없습니다")

@app.get("/api/profile/{user_id}/watchlist")
async def get_user_watchlist(user_id: str):
    """사용자 관심 종목"""
    if user_id == "user123":
        return ["삼성전자", "NAVER", "카카오", "LG에너지솔루션"]
    raise HTTPException(status_code=404, detail="사용자를 찾을 수 없습니다")

@app.put("/api/profile/{user_id}")
async def update_user_profile(user_id: str, profile_data: dict):
    """사용자 프로필 업데이트"""
    if user_id == "user123":
        return {
            "status": "success",
            "message": "프로필이 성공적으로 업데이트되었습니다.",
            "profile": profile_data
        }
    raise HTTPException(status_code=404, detail="사용자를 찾을 수 없습니다")

@app.put("/api/profile/{user_id}/notifications")
async def update_user_notifications(user_id: str, notifications: dict):
    """사용자 알림 설정 업데이트"""
    if user_id == "user123":
        return {
            "status": "success",
            "message": "알림 설정이 업데이트되었습니다.",
            "notifications": notifications
        }
    raise HTTPException(status_code=404, detail="사용자를 찾을 수 없습니다")

@app.post("/api/profile/{user_id}/goals")
async def add_user_goal(user_id: str, goal_data: dict):
    """사용자 투자 목표 추가"""
    if user_id == "user123":
        return {
            "status": "success",
            "message": "투자 목표가 추가되었습니다.",
            "goal": goal_data
        }
    raise HTTPException(status_code=404, detail="사용자를 찾을 수 없습니다")

if __name__ == "__main__":
    uvicorn.run(app, host="0.0.0.0", port=8000) 