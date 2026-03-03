from rest_framework import status
from rest_framework.permissions import AllowAny
from rest_framework.response import Response
from rest_framework.views import APIView

from .serializers import CryptoFuturesSerializer, ForexPositionSizeSerializer, RiskRewardSerializer
from .services import crypto_futures_position, forex_position_size, risk_reward


class ForexPositionSizeView(APIView):
    permission_classes = [AllowAny]

    def post(self, request, *args, **kwargs):
        serializer = ForexPositionSizeSerializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        data = forex_position_size(**serializer.validated_data)
        return Response(data, status=status.HTTP_200_OK)


class CryptoFuturesView(APIView):
    permission_classes = [AllowAny]

    def post(self, request, *args, **kwargs):
        serializer = CryptoFuturesSerializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        data = crypto_futures_position(**serializer.validated_data)
        return Response(data, status=status.HTTP_200_OK)


class RiskRewardView(APIView):
    permission_classes = [AllowAny]

    def post(self, request, *args, **kwargs):
        serializer = RiskRewardSerializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        data = risk_reward(**serializer.validated_data)
        return Response(data, status=status.HTTP_200_OK)

