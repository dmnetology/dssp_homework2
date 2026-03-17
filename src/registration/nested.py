# src/registration/nested.py
from __future__ import annotations

from typing import Any

from pydantic import BaseModel


class TreeNode(BaseModel):
    """
    Рекурсивная модель узла дерева.

    Каждый узел содержит:
    - data: полезные данные любого типа;
    - child: ссылку на следующий дочерний узел или None.

    Эта модель демонстрирует работу pydantic
    со вложенными и рекурсивными структурами данных.
    """

    data: Any
    child: "TreeNode | None" = None


def parse_nested_data(data: dict) -> TreeNode:
    """
    Преобразует вложенный словарь в объект TreeNode.

    Pydantic рекурсивно обрабатывает поле child:
    если внутри находится словарь, он будет автоматически
    преобразован в новый объект TreeNode.

    Пример:
    {
        "data": "root",
        "child": {
            "data": "child1",
            "child": {
                "data": 123
            }
        }
    }
    """
    # Вся логика рекурсивного создания объектов здесь скрыта внутри pydantic:
    # достаточно передать исходный словарь в модель.
    return TreeNode(**data)