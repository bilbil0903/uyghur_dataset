# -*- coding: utf-8 -*-
"""
يولۇچى (Yoluchi) 驾照考试题库使用示例
"""

import sqlite3
import os

DB_PATH = os.path.join(os.path.dirname(__file__), "yoluchi.db")


def get_connection():
    return sqlite3.connect(DB_PATH)


def get_statistics():
    """获取统计信息"""
    conn = get_connection()
    stats = {
        "total_questions": conn.execute("SELECT COUNT(*) FROM ExamQuestion").fetchone()[
            0
        ],
    }
    conn.close()
    return stats


def get_all_questions():
    """获取所有题目"""
    conn = get_connection()
    questions = conn.execute("""
        SELECT ID, Category, Result, MediaType, TestType, ChapterID
        FROM ExamQuestion
    """).fetchall()
    conn.close()
    return questions


def get_question_by_id(qid):
    """根据ID查询题目"""
    conn = get_connection()
    question = conn.execute(
        """
        SELECT * FROM ExamQuestion WHERE ID = ?
    """,
        (qid,),
    ).fetchone()
    conn.close()
    return question


def main():
    print("=== يولۇچى 题库统计 ===\n")

    stats = get_statistics()
    print(f"总题数: {stats['total_questions']}")

    print("\n=== 题目示例 ===\n")
    questions = get_all_questions()[:10]
    for q in questions:
        print(f"ID: {q[0]}, Category: {q[1]}, Answer: {q[2]}, Chapter: {q[5]}")

    print("\n=== 题目详情 ===\n")
    q = get_question_by_id(1)
    if q:
        print(f"ID: {q[0]}")
        print(f"Category: {q[1]}")
        print(f"Question (encrypted): {q[2][:30].hex() if q[2] else None}")
        print(f"AnswerA (encrypted): {q[3][:20].hex() if q[3] else None}")
        print(f"Answer: {q[7]}")


if __name__ == "__main__":
    main()
