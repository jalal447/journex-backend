from rest_framework import status
from django.shortcuts import get_object_or_404
from rest_framework.permissions import IsAuthenticated
from rest_framework.response import Response
from rest_framework.views import APIView

from .models import Trade
from .permissions import IsOwner
from .serializers import TradeCreateUpdateSerializer, TradeReadSerializer
from .services import create_trade, list_user_trades, update_trade


class TradeListCreateView(APIView):
    permission_classes = [IsAuthenticated]

    def get(self, request, *args, **kwargs):
        queryset = list_user_trades(user=request.user)
        serializer = TradeReadSerializer(queryset, many=True, context={"request": request})
        return Response(serializer.data, status=status.HTTP_200_OK)

    def post(self, request, *args, **kwargs):
        serializer = TradeCreateUpdateSerializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        trade = create_trade(user=request.user, data=serializer.validated_data)
        return Response(
            TradeReadSerializer(trade, context={"request": request}).data,
            status=status.HTTP_201_CREATED,
        )


class TradeDetailView(APIView):
    permission_classes = [IsAuthenticated, IsOwner]

    def get_object(self, request, pk):
        trade = get_object_or_404(Trade, pk=pk)
        self.check_object_permissions(request, trade)
        return trade

    def get(self, request, pk, *args, **kwargs):
        trade = self.get_object(request, pk)
        return Response(
            TradeReadSerializer(trade, context={"request": request}).data,
            status=status.HTTP_200_OK,
        )

    def patch(self, request, pk, *args, **kwargs):
        trade = self.get_object(request, pk)
        serializer = TradeCreateUpdateSerializer(instance=trade, data=request.data, partial=True)
        serializer.is_valid(raise_exception=True)
        updated = update_trade(trade=trade, data=serializer.validated_data)
        return Response(
            TradeReadSerializer(updated, context={"request": request}).data,
            status=status.HTTP_200_OK,
        )

    def delete(self, request, pk, *args, **kwargs):
        trade = self.get_object(request, pk)
        trade.delete()
        return Response(status=status.HTTP_204_NO_CONTENT)
