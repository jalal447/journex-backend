from django.urls import path

from .views import (
    AvgRRView,
    DashboardSummaryView,
    EquityCurveView,
    PairPerformanceView,
    PnLCalendarView,
    SessionPerformanceView,
    TotalPnLView,
    WinRateView,
)


urlpatterns = [
    path("dashboard-summary/", DashboardSummaryView.as_view(), name="dashboard-summary"),
    path("win-rate/", WinRateView.as_view(), name="win-rate"),
    path("avg-rr/", AvgRRView.as_view(), name="avg-rr"),
    path("total-pnl/", TotalPnLView.as_view(), name="total-pnl"),
    path("equity-curve/", EquityCurveView.as_view(), name="equity-curve"),
    path("session-performance/", SessionPerformanceView.as_view(), name="session-performance"),
    path("pair-performance/", PairPerformanceView.as_view(), name="pair-performance"),
    path("pnl-calendar/", PnLCalendarView.as_view(), name="pnl-calendar"),
]

