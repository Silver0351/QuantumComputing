"""Pepe reaction animations for tab interactions"""
import streamlit as st
import base64
import os
import random
import time
from typing import List, Dict, Optional

# Define Pepe reactions as base64 encoded data
PEPE_REACTIONS = {
    "happy": """
    data:image/svg+xml;base64,PHN2ZyB3aWR0aD0iMjAwIiBoZWlnaHQ9IjIwMCIgeG1sbnM9Imh0dHA6Ly93d3cudzMub3JnLzIwMDAvc3ZnIj4KICA8IS0tIEhhcHB5IFBlcGUgLSBTaW1wbGUgU1ZHIHZlcnNpb24gLS0+CiAgPGcgZmlsbD0ibm9uZSI+CiAgICA8Y2lyY2xlIGN4PSIxMDAiIGN5PSIxMDAiIHI9IjkwIiBmaWxsPSIjYWVmZjkwIiBzdHJva2U9IiM0Yzk5MmUiIHN0cm9rZS13aWR0aD0iMyIvPgogICAgPCEtLSBFeWVzIC0tPgogICAgPGVsbGlwc2UgY3g9IjcwIiBjeT0iODAiIHJ4PSIxNSIgcnk9IjIwIiBmaWxsPSJ3aGl0ZSIgc3Ryb2tlPSJibGFjayIgc3Ryb2tlLXdpZHRoPSIyIi8+CiAgICA8ZWxsaXBzZSBjeD0iMTMwIiBjeT0iODAiIHJ4PSIxNSIgcnk9IjIwIiBmaWxsPSJ3aGl0ZSIgc3Ryb2tlPSJibGFjayIgc3Ryb2tlLXdpZHRoPSIyIi8+CiAgICA8Y2lyY2xlIGN4PSI3MCIgY3k9IjgwIiByPSI1IiBmaWxsPSJibGFjayIvPgogICAgPGNpcmNsZSBjeD0iMTMwIiBjeT0iODAiIHI9IjUiIGZpbGw9ImJsYWNrIi8+CiAgICA8IS0tIE1vdXRoIC0tPgogICAgPHBhdGggZD0iTTYwLDEzMCBRMTAwLDE3MCAxNDAsMTMwIiBzdHJva2U9IiMzZDc4MjIiIHN0cm9rZS13aWR0aD0iMyIgc3Ryb2tlLWxpbmVjYXA9InJvdW5kIiBmaWxsPSJub25lIi8+CiAgPC9nPgogIDxhbmltYXRlVHJhbnNmb3JtIGF0dHJpYnV0ZU5hbWU9InRyYW5zZm9ybSIgdHlwZT0ic2NhbGUiIGZyb209IjAuMiIgdG89IjEuMCIgYmVnaW49IjBzIiBkdXI9IjAuM3MiIGZpbGw9ImZyZWV6ZSIvPgo8L3N2Zz4=
    """,
    "excited": """
    data:image/svg+xml;base64,PHN2ZyB3aWR0aD0iMjAwIiBoZWlnaHQ9IjIwMCIgeG1sbnM9Imh0dHA6Ly93d3cudzMub3JnLzIwMDAvc3ZnIj4KICA8IS0tIEV4Y2l0ZWQgUGVwZSAtIFNpbXBsZSBTVkcgdmVyc2lvbiAtLT4KICA8ZyBmaWxsPSJub25lIj4KICAgIDxjaXJjbGUgY3g9IjEwMCIgY3k9IjEwMCIgcj0iOTAiIGZpbGw9IiNhZWZmOTAiIHN0cm9rZT0iIzRjOTkyZSIgc3Ryb2tlLXdpZHRoPSIzIi8+CiAgICA8IS0tIEV5ZXMgLS0+CiAgICA8ZWxsaXBzZSBjeD0iNzAiIGN5PSI3MCIgcng9IjE4IiByeT0iMjUiIGZpbGw9IndoaXRlIiBzdHJva2U9ImJsYWNrIiBzdHJva2Utd2lkdGg9IjIiLz4KICAgIDxlbGxpcHNlIGN4PSIxMzAiIGN5PSI3MCIgcng9IjE4IiByeT0iMjUiIGZpbGw9IndoaXRlIiBzdHJva2U9ImJsYWNrIiBzdHJva2Utd2lkdGg9IjIiLz4KICAgIDxjaXJjbGUgY3g9IjcwIiBjeT0iNzAiIHI9IjciIGZpbGw9ImJsYWNrIj4KICAgICAgPGFuaW1hdGUgYXR0cmlidXRlTmFtZT0iciIgdmFsdWVzPSI3OzU7NyIgZHVyPSIwLjVzIiByZXBlYXRDb3VudD0iMyIvPgogICAgPC9jaXJjbGU+CiAgICA8Y2lyY2xlIGN4PSIxMzAiIGN5PSI3MCIgcj0iNyIgZmlsbD0iYmxhY2siPgogICAgICA8YW5pbWF0ZSBhdHRyaWJ1dGVOYW1lPSJyIiB2YWx1ZXM9Ijc7NTs3IiBkdXI9IjAuNXMiIHJlcGVhdENvdW50PSIzIi8+CiAgICA8L2NpcmNsZT4KICAgIDwhLS0gTW91dGggLS0+CiAgICA8cGF0aCBkPSJNNTUsMTIwIFExMDAsMTgwIDE0NSwxMjAiIHN0cm9rZT0iIzNkNzgyMiIgc3Ryb2tlLXdpZHRoPSI0IiBzdHJva2UtbGluZWNhcD0icm91bmQiIGZpbGw9Im5vbmUiLz4KICAgIDxwYXRoIGQ9Ik02NSwxMjAgUTEwMCwxMzAgMTM1LDEyMCIgc3Ryb2tlPSJub25lIiBmaWxsPSIjM2Q3ODIyIi8+CiAgICA8IS0tIFNwYXJrbGVzIC0tPgogICAgPGcgc3Ryb2tlPSIjZmZjYzAwIiBzdHJva2Utd2lkdGg9IjIiPgogICAgICA8cGF0aCBkPSJNMzAsNDAgTDM1LDUwIEw0MCw0MCBMNDUsNTAiIC8+CiAgICAgIDxwYXRoIGQ9Ik0xNjAsNDAgTDE2NSw1MCBMMTY1LDQwIEwxNzAsNTAiIC8+CiAgICAgIDxwYXRoIGQ9Ik01MCwyMCBMNjAsMjUgTDUwLDMwIEw2MCwzNSIgLz4KICAgICAgPHBhdGggZD0iTTEzMCwyMCBMMTQwLDI1IEwxMzAsMzAgTDE0MCwzNSIgLz4KICAgIDwvZz4KICA8L2c+CiAgPGFuaW1hdGVUcmFuc2Zvcm0gYXR0cmlidXRlTmFtZT0idHJhbnNmb3JtIiB0eXBlPSJzY2FsZSIgZnJvbT0iMC4yIiB0bz0iMS4yIiBiZWdpbj0iMHMiIGR1cj0iMC4ycyIgZmlsbD0iZnJlZXplIi8+Cjwvc3ZnPg==
    """,
    "curious": """
    data:image/svg+xml;base64,PHN2ZyB3aWR0aD0iMjAwIiBoZWlnaHQ9IjIwMCIgeG1sbnM9Imh0dHA6Ly93d3cudzMub3JnLzIwMDAvc3ZnIj4KICA8IS0tIEN1cmlvdXMgUGVwZSAtIFNpbXBsZSBTVkcgdmVyc2lvbiAtLT4KICA8ZyBmaWxsPSJub25lIj4KICAgIDxjaXJjbGUgY3g9IjEwMCIgY3k9IjEwMCIgcj0iOTAiIGZpbGw9IiNhZWZmOTAiIHN0cm9rZT0iIzRjOTkyZSIgc3Ryb2tlLXdpZHRoPSIzIj4KICAgICAgPGFuaW1hdGVUcmFuc2Zvcm0gYXR0cmlidXRlTmFtZT0idHJhbnNmb3JtIiB0eXBlPSJyb3RhdGUiIGZyb209Ii01IDEwMCAxMDAiIHRvPSI1IDEwMCAxMDAiIGR1cj0iMC41cyIgcmVwZWF0Q291bnQ9IjMiLz4KICAgIDwvY2lyY2xlPgogICAgPCEtLSBFeWVzIC0tPgogICAgPGVsbGlwc2UgY3g9IjcwIiBjeT0iODAiIHJ4PSIxNSIgcnk9IjE3IiBmaWxsPSJ3aGl0ZSIgc3Ryb2tlPSJibGFjayIgc3Ryb2tlLXdpZHRoPSIyIi8+CiAgICA8ZWxsaXBzZSBjeD0iMTMwIiBjeT0iODAiIHJ4PSIxNSIgcnk9IjE3IiBmaWxsPSJ3aGl0ZSIgc3Ryb2tlPSJibGFjayIgc3Ryb2tlLXdpZHRoPSIyIi8+CiAgICA8Y2lyY2xlIGN4PSI3NSIgY3k9IjgwIiByPSI2IiBmaWxsPSJibGFjayI+CiAgICAgIDxhbmltYXRlVHJhbnNmb3JtIGF0dHJpYnV0ZU5hbWU9InRyYW5zZm9ybSIgdHlwZT0idHJhbnNsYXRlIiBmcm9tPSIwIDAiIHRvPSItNiAwIiBkdXI9IjAuNXMiIHJlcGVhdENvdW50PSIzIi8+CiAgICA8L2NpcmNsZT4KICAgIDxjaXJjbGUgY3g9IjEzNSIgY3k9IjgwIiByPSI2IiBmaWxsPSJibGFjayI+CiAgICAgIDxhbmltYXRlVHJhbnNmb3JtIGF0dHJpYnV0ZU5hbWU9InRyYW5zZm9ybSIgdHlwZT0idHJhbnNsYXRlIiBmcm9tPSIwIDAiIHRvPSItNiAwIiBkdXI9IjAuNXMiIHJlcGVhdENvdW50PSIzIi8+CiAgICA8L2NpcmNsZT4KICAgIDwhLS0gRXllYnJvdyAtLT4KICAgIDxwYXRoIGQ9Ik02MCw2MCBMODAsNjgiIHN0cm9rZT0iIzNkNzgyMiIgc3Ryb2tlLXdpZHRoPSIzIiBzdHJva2UtbGluZWNhcD0icm91bmQiLz4KICAgIDxwYXRoIGQ9Ik0xNDAsNjAgTDEyMCw2OCIgc3Ryb2tlPSIjM2Q3ODIyIiBzdHJva2Utd2lkdGg9IjMiIHN0cm9rZS1saW5lY2FwPSJyb3VuZCIvPgogICAgPCEtLSBNb3V0aCAtLT4KICAgIDxwYXRoIGQ9Ik04MCwxMzAgUTEwMCwxMzUgMTIwLDEzMCIgc3Ryb2tlPSIjM2Q3ODIyIiBzdHJva2Utd2lkdGg9IjMiIHN0cm9rZS1saW5lY2FwPSJyb3VuZCIgc3Ryb2tlLWxpbmVqb2luPSJyb3VuZCIgZmlsbD0ibm9uZSIvPgogICAgPCEtLSBRdWVzdGlvbiBtYXJrIC0tPgogICAgPHRleHQgeD0iMTYwIiB5PSI4MCIgZm9udC1mYW1pbHk9IkFyaWFsIiBmb250LXNpemU9IjI0IiBmaWxsPSIjM2Q3ODIyIiBzdHJva2U9IiMzZDc4MjIiIHN0cm9rZS13aWR0aD0iMSI+PzwvdGV4dD4KICA8L2c+CiAgPGFuaW1hdGVUcmFuc2Zvcm0gYXR0cmlidXRlTmFtZT0idHJhbnNmb3JtIiB0eXBlPSJzY2FsZSIgZnJvbT0iMC4yIiB0bz0iMS4wIiBiZWdpbj0iMHMiIGR1cj0iMC4zcyIgZmlsbD0iZnJlZXplIi8+Cjwvc3ZnPg==
    """,
    "surprised": """
    data:image/svg+xml;base64,PHN2ZyB3aWR0aD0iMjAwIiBoZWlnaHQ9IjIwMCIgeG1sbnM9Imh0dHA6Ly93d3cudzMub3JnLzIwMDAvc3ZnIj4KICA8IS0tIFN1cnByaXNlZCBQZXBlIC0gU2ltcGxlIFNWRyB2ZXJzaW9uIC0tPgogIDxnIGZpbGw9Im5vbmUiPgogICAgPGNpcmNsZSBjeD0iMTAwIiBjeT0iMTAwIiByPSI5MCIgZmlsbD0iI2FlZmY5MCIgc3Ryb2tlPSIjNGM5OTJlIiBzdHJva2Utd2lkdGg9IjMiLz4KICAgIDwhLS0gRXllcyAtLT4KICAgIDxlbGxpcHNlIGN4PSI3MCIgY3k9IjgwIiByeD0iMjAiIHJ5PSIyNCIgZmlsbD0id2hpdGUiIHN0cm9rZT0iYmxhY2siIHN0cm9rZS13aWR0aD0iMiI+CiAgICAgIDxhbmltYXRlIGF0dHJpYnV0ZU5hbWU9InJ5IiB2YWx1ZXM9IjI0OzE2OzI0IiBkdXI9IjAuNXMiIHJlcGVhdENvdW50PSIyIi8+CiAgICA8L2VsbGlwc2U+CiAgICA8ZWxsaXBzZSBjeD0iMTMwIiBjeT0iODAiIHJ4PSIyMCIgcnk9IjI0IiBmaWxsPSJ3aGl0ZSIgc3Ryb2tlPSJibGFjayIgc3Ryb2tlLXdpZHRoPSIyIj4KICAgICAgPGFuaW1hdGUgYXR0cmlidXRlTmFtZT0icnkiIHZhbHVlcz0iMjQ7MTY7MjQiIGR1cj0iMC41cyIgcmVwZWF0Q291bnQ9IjIiLz4KICAgIDwvZWxsaXBzZT4KICAgIDxjaXJjbGUgY3g9IjcwIiBjeT0iODAiIHI9IjgiIGZpbGw9ImJsYWNrIi8+CiAgICA8Y2lyY2xlIGN4PSIxMzAiIGN5PSI4MCIgcj0iOCIgZmlsbD0iYmxhY2siLz4KICAgIDwhLS0gRXllYnJvd3MgLS0+CiAgICA8cGF0aCBkPSJNNTAsNjAgTDkwLDU1IiBzdHJva2U9IiMzZDc4MjIiIHN0cm9rZS13aWR0aD0iMyIgc3Ryb2tlLWxpbmVjYXA9InJvdW5kIi8+CiAgICA8cGF0aCBkPSJNMTUwLDYwIEwxMTAsNTUiIHN0cm9rZT0iIzNkNzgyMiIgc3Ryb2tlLXdpZHRoPSIzIiBzdHJva2UtbGluZWNhcD0icm91bmQiLz4KICAgIDwhLS0gTW91dGggLS0+CiAgICA8Y2lyY2xlIGN4PSIxMDAiIGN5PSIxMzUiIHI9IjIwIiBmaWxsPSIjM2Q3ODIyIiBzdHJva2U9ImJsYWNrIiBzdHJva2Utd2lkdGg9IjEiLz4KICAgIDwhLS0gU3VycHJpc2UgbGluZXMgLS0+CiAgICA8ZyBzdHJva2U9IiMzZDc4MjIiIHN0cm9rZS13aWR0aD0iMiIgc3Ryb2tlLWxpbmVjYXA9InJvdW5kIj4KICAgICAgPHBhdGggZD0iTTQwLDQwIEw1MCw1MCIgLz4KICAgICAgPHBhdGggZD0iTTE2MCw0MCBMMTU1LDUwIiAvPgogICAgICA8cGF0aCBkPSJNMzAsODAgTDQwLDgwIiAvPgogICAgICA8cGF0aCBkPSJNMTcwLDgwIEwxNjAsODAiIC8+CiAgICAgIDxwYXRoIGQ9Ik00MCwxMjAgTDUwLDExMCIgLz4KICAgICAgPHBhdGggZD0iTTE2MCwxMjAgTDE1MCwxMTAiIC8+CiAgICA8L2c+CiAgPC9nPgogIDxhbmltYXRlVHJhbnNmb3JtIGF0dHJpYnV0ZU5hbWU9InRyYW5zZm9ybSIgdHlwZT0ic2NhbGUiIGZyb209IjAuMiIgdG89IjEuMiIgYmVnaW49IjBzIiBkdXI9IjAuNHMiIGZpbGw9ImZyZWV6ZSIvPgo8L3N2Zz4=
    """,
    "dancing": """
    data:image/svg+xml;base64,PHN2ZyB3aWR0aD0iMjAwIiBoZWlnaHQ9IjIwMCIgeG1sbnM9Imh0dHA6Ly93d3cudzMub3JnLzIwMDAvc3ZnIj4KICA8IS0tIERhbmNpbmcgUGVwZSAtIFNpbXBsZSBTVkcgdmVyc2lvbiAtLT4KICA8ZyBmaWxsPSJub25lIj4KICAgIDwhLS0gTWFpbiBib2R5IHdpdGggZGFuY2luZyBhbmltYXRpb24gLS0+CiAgICA8Y2lyY2xlIGN4PSIxMDAiIGN5PSIxMDAiIHI9IjkwIiBmaWxsPSIjYWVmZjkwIiBzdHJva2U9IiM0Yzk5MmUiIHN0cm9rZS13aWR0aD0iMyI+CiAgICAgIDxhbmltYXRlVHJhbnNmb3JtIGF0dHJpYnV0ZU5hbWU9InRyYW5zZm9ybSIgdHlwZT0idHJhbnNsYXRlIiBmcm9tPSItMTAgMCIgdG89IjEwIDAiIGR1cj0iMC4zcyIgcmVwZWF0Q291bnQ9ImluZGVmaW5pdGUiIGFkZGl0aXZlPSJyZXBsYWNlIi8+CiAgICAgIDxhbmltYXRlVHJhbnNmb3JtIGF0dHJpYnV0ZU5hbWU9InRyYW5zZm9ybSIgdHlwZT0ic2NhbGUiIGZyb09tPSIwLjk1IiBvPSIxLjA1IiBkdXI9IjAuNnMiIHJlcGVhdENvdW50PSJpbmRlZmluaXRlIiBhZGRpdGl2ZT0ic3VtIi8+CiAgICA8L2NpcmNsZT4KICAgIDwhLS0gRXllcyAtLT4KICAgIDxlbGxpcHNlIGN4PSI3MCIgY3k9IjgwIiByeD0iMTUiIHJ5PSIyMCIgZmlsbD0id2hpdGUiIHN0cm9rZT0iYmxhY2siIHN0cm9rZS13aWR0aD0iMiI+CiAgICAgIDxhbmltYXRlVHJhbnNmb3JtIGF0dHJpYnV0ZU5hbWU9InRyYW5zZm9ybSIgdHlwZT0idHJhbnNsYXRlIiBmcm9tPSItMTAgMCIgdG89IjEwIDAiIGR1cj0iMC4zcyIgcmVwZWF0Q291bnQ9ImluZGVmaW5pdGUiLz4KICAgIDwvZWxsaXBzZT4KICAgIDxlbGxpcHNlIGN4PSIxMzAiIGN5PSI4MCIgcng9IjE1IiByeT0iMjAiIGZpbGw9IndoaXRlIiBzdHJva2U9ImJsYWNrIiBzdHJva2Utd2lkdGg9IjIiPgogICAgICA8YW5pbWF0ZVRyYW5zZm9ybSBhdHRyaWJ1dGVOYW1lPSJ0cmFuc2Zvcm0iIHR5cGU9InRyYW5zbGF0ZSIgZnJvbT0iLTEwIDAiIHRvPSIxMCAwIiBkdXI9IjAuM3MiIHJlcGVhdENvdW50PSJpbmRlZmluaXRlIi8+CiAgICA8L2VsbGlwc2U+CiAgICA8Y2lyY2xlIGN4PSI3MCIgY3k9IjgwIiByPSI1IiBmaWxsPSJibGFjayI+CiAgICAgIDxhbmltYXRlVHJhbnNmb3JtIGF0dHJpYnV0ZU5hbWU9InRyYW5zZm9ybSIgdHlwZT0idHJhbnNsYXRlIiBmcm9tPSItMTAgMCIgdG89IjEwIDAiIGR1cj0iMC4zcyIgcmVwZWF0Q291bnQ9ImluZGVmaW5pdGUiLz4KICAgIDwvY2lyY2xlPgogICAgPGNpcmNsZSBjeD0iMTMwIiBjeT0iODAiIHI9IjUiIGZpbGw9ImJsYWNrIj4KICAgICAgPGFuaW1hdGVUcmFuc2Zvcm0gYXR0cmlidXRlTmFtZT0idHJhbnNmb3JtIiB0eXBlPSJ0cmFuc2xhdGUiIGZyb209Ii0xMCAwIiB0bz0iMTAgMCIgZHVyPSIwLjNzIiByZXBlYXRDb3VudD0iaW5kZWZpbml0ZSIvPgogICAgPC9jaXJjbGU+CiAgICA8IS0tIE1vdXRoIC0tPgogICAgPHBhdGggZD0iTTcwLDEyNSBRMTAwLDE1MCAxMzAsMTI1IiBzdHJva2U9IiMzZDc4MjIiIHN0cm9rZS13aWR0aD0iMyIgc3Ryb2tlLWxpbmVjYXA9InJvdW5kIiBmaWxsPSJub25lIj4KICAgICAgPGFuaW1hdGVUcmFuc2Zvcm0gYXR0cmlidXRlTmFtZT0idHJhbnNmb3JtIiB0eXBlPSJ0cmFuc2xhdGUiIGZyb209Ii0xMCAwIiB0bz0iMTAgMCIgZHVyPSIwLjNzIiByZXBlYXRDb3VudD0iaW5kZWZpbml0ZSIvPgogICAgPC9wYXRoPgogICAgPCEtLSBEYW5jZSBwYXJ0eSBoYXQgLS0+CiAgICA8cGF0aCBkPSJNNjAsMzAgTDE0MCwzMCBMMTUwLDUwIEw1MCw1MCBaIiBmaWxsPSIjZmYwMDk5IiBzdHJva2U9IiMwMDAwMDAiIHN0cm9rZS13aWR0aD0iMiI+CiAgICAgIDxhbmltYXRlVHJhbnNmb3JtIGF0dHJpYnV0ZU5hbWU9InRyYW5zZm9ybSIgdHlwZT0idHJhbnNsYXRlIiBmcm9tPSItMTAgMCIgdG89IjEwIDAiIGR1cj0iMC4zcyIgcmVwZWF0Q291bnQ9ImluZGVmaW5pdGUiLz4KICAgIDwvcGF0aD4KICAgIDxwYXRoIGQ9Ik02MCwzMCBMMTAwLDEwIEwxNDAsMzAiIGZpbGw9Im5vbmUiIHN0cm9rZT0iIzAwMDAwMCIgc3Ryb2tlLXdpZHRoPSIyIj4KICAgICAgPGFuaW1hdGVUcmFuc2Zvcm0gYXR0cmlidXRlTmFtZT0idHJhbnNmb3JtIiB0eXBlPSJ0cmFuc2xhdGUiIGZyb209Ii0xMCAwIiB0bz0iMTAgMCIgZHVyPSIwLjNzIiByZXBlYXRDb3VudD0iaW5kZWZpbml0ZSIvPgogICAgPC9wYXRoPgogICAgPCEtLSBEYW5jZSBtdXNpYyBub3RlcyAtLT4KICAgIDxnIGZpbGw9IiMzZDc4MjIiPgogICAgICA8cGF0aCBkPSJNMzAsNjAgQzMzLDYwIDM2LDYzIDM2LDY2IEM5MCw2MyAyNyw2OSAyNCw2NiBDMjEsNjMgMjcsNjAgMzAsNjAiPgogICAgICAgIDxhbmltYXRlVHJhbnNmb3JtIGF0dHJpYnV0ZU5hbWU9InRyYW5zZm9ybSIgdHlwZT0icm90YXRlIiBmcm9tPSIwIDMwIDYwIiB0bz0iMzYwIDMwIDYwIiBkdXI9IjJzIiByZXBlYXRDb3VudD0iaW5kZWZpbml0ZSIvPgogICAgICA8L3BhdGg+CiAgICAgIDxwYXRoIGQ9Ik0xNzAsNjAgQzE3Myw2MCAxNzYsNjMgMTc2LDY2IEMxNzYsNjkgMTczLDcyIDE3MCw3MiBDMTY3LDcyIDE2NCw2OSAxNjQsNjYgQzE2NCw2MyAxNjcsNjAgMTcwLDYwIj4KICAgICAgICA8YW5pbWF0ZVRyYW5zZm9ybSBhdHRyaWJ1dGVOYW1lPSJ0cmFuc2Zvcm0iIHR5cGU9InJvdGF0ZSIgZnJvbT0iMCAxNzAgNjAiIHRvPSIzNjAgMTcwIDYwIiBkdXI9IjEuNXMiIHJlcGVhdENvdW50PSJpbmRlZmluaXRlIi8+CiAgICAgIDwvcGF0aD4KICAgIDwvZz4KICA8L2c+CiAgPGFuaW1hdGVUcmFuc2Zvcm0gYXR0cmlidXRlTmFtZT0idHJhbnNmb3JtIiB0eXBlPSJzY2FsZSIgZnJvbT0iMC4yIiB0bz0iMS4wIiBiZWdpbj0iMHMiIGR1cj0iMC4zcyIgZmlsbD0iZnJlZXplIi8+Cjwvc3ZnPg==
    """
}

def initialize_pepe_states():
    """Initialize Pepe reaction states in the session state"""
    if 'pepe_reactions' not in st.session_state:
        st.session_state.pepe_reactions = {
            'show_pepe': False,
            'last_tab_change': time.time(),
            'pepe_type': None,
            'animation_duration': 3.0,  # seconds to show the animation
            'last_position': {'x': 0, 'y': 0}
        }
    if 'last_active_tab' not in st.session_state:
        st.session_state.last_active_tab = st.session_state.get('active_tab', 'Home')

def get_random_pepe_reaction() -> str:
    """Get a random Pepe reaction type"""
    return random.choice(list(PEPE_REACTIONS.keys()))

def inject_pepe_css():
    """Inject CSS for Pepe animations"""
    st.markdown("""
    <style>
    .pepe-reaction {
        position: fixed;
        z-index: 9999;
        pointer-events: none;
        transition: opacity 0.5s ease-out;
    }
    </style>
    """, unsafe_allow_html=True)

def show_pepe_reaction():
    """Show a random Pepe reaction when tab changes"""
    initialize_pepe_states()
    
    # Check if active tab changed
    current_tab = st.session_state.get('active_tab', 'Home')
    last_tab = st.session_state.get('last_active_tab', 'Home')
    
    if current_tab != last_tab:
        # Tab has changed, show Pepe reaction
        st.session_state.pepe_reactions['show_pepe'] = True
        st.session_state.pepe_reactions['last_tab_change'] = time.time()
        st.session_state.pepe_reactions['pepe_type'] = get_random_pepe_reaction()
        
        # Generate random position on screen (avoiding edges)
        viewport_width = 100  # Use percentages
        viewport_height = 100
        margin = 20  # % margin from edges
        
        x_pos = random.randint(margin, viewport_width - margin)
        y_pos = random.randint(margin, viewport_height - margin)
        
        st.session_state.pepe_reactions['last_position'] = {'x': x_pos, 'y': y_pos}
        st.session_state.last_active_tab = current_tab
    
    # Check if we should hide the Pepe reaction based on time elapsed
    if st.session_state.pepe_reactions['show_pepe']:
        time_elapsed = time.time() - st.session_state.pepe_reactions['last_tab_change']
        if time_elapsed > st.session_state.pepe_reactions['animation_duration']:
            st.session_state.pepe_reactions['show_pepe'] = False
    
    # Render Pepe reaction if needed
    if st.session_state.pepe_reactions['show_pepe']:
        pepe_type = st.session_state.pepe_reactions['pepe_type']
        pos = st.session_state.pepe_reactions['last_position']
        
        # Render the Pepe reaction SVG
        pepe_img = PEPE_REACTIONS[pepe_type].strip()
        
        # Create HTML with positioning and animation
        pepe_html = f"""
        <div class="pepe-reaction" 
             style="left: {pos['x']}%; top: {pos['y']}%; opacity: 1;">
            <img src="{pepe_img}" width="150px" height="150px" />
        </div>
        
        <script>
            // Add fade-out effect
            setTimeout(function() {{
                const pepe = document.querySelector('.pepe-reaction');
                if (pepe) {{
                    pepe.style.opacity = '0';
                }}
            }}, {(st.session_state.pepe_reactions['animation_duration'] - 0.5) * 1000});
        </script>
        """
        
        st.markdown(pepe_html, unsafe_allow_html=True)

def initialize_pepe_reactions():
    """Initialize Pepe reactions in the app"""
    inject_pepe_css()
    show_pepe_reaction()