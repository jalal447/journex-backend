from rest_framework import status
from rest_framework.permissions import IsAuthenticated
from rest_framework.response import Response
from rest_framework.views import APIView

from .services import (
    get_avg_rr,
    get_dashboard_summary,
    get_equity_curve,
    get_pair_performance,
    get_pnl_calendar,
    get_session_performance,
    get_total_pnl,
    get_win_rate,
)


class DashboardSummaryView(APIView):
    permission_classes = [IsAuthenticated]

    def get(self, request, *args, **kwargs):
        return Response(get_dashboard_summary(user=request.user), status=status.HTTP_200_OK)


class WinRateView(APIView):
    permission_classes = [IsAuthenticated]

    def get(self, request, *args, **kwargs):
        return Response(get_win_rate(user=request.user), status=status.HTTP_200_OK)


class AvgRRView(APIView):
    permission_classes = [IsAuthenticated]

    def get(self, request, *args, **kwargs):
        return Response(get_avg_rr(user=request.user), status=status.HTTP_200_OK)


class TotalPnLView(APIView):
    permission_classes = [IsAuthenticated]

    def get(self, request, *args, **kwargs):
        return Response(get_total_pnl(user=request.user), status=status.HTTP_200_OK)


class EquityCurveView(APIView):
    permission_classes = [IsAuthenticated]

    def get(self, request, *args, **kwargs):
        return Response(get_equity_curve(user=request.user), status=status.HTTP_200_OK)


class SessionPerformanceView(APIView):
    permission_classes = [IsAuthenticated]

    def get(self, request, *args, **kwargs):
        return Response(get_session_performance(user=request.user), status=status.HTTP_200_OK)


class PairPerformanceView(APIView):
    permission_classes = [IsAuthenticated]

    def get(self, request, *args, **kwargs):
        return Response(get_pair_performance(user=request.user), status=status.HTTP_200_OK)


class PnLCalendarView(APIView):
    permission_classes = [IsAuthenticated]

    def get(self, request, *args, **kwargs):
        return Response(get_pnl_calendar(user=request.user), status=status.HTTP_200_OK)

