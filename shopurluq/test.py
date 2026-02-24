# -*- coding: utf-8 -*-
"""
维吾尔语驾考题库使用示例
shopurluq - Uyghur Driving License Exam Database
"""

import sqlite3
import os

DB_PATH = os.path.join(os.path.dirname(__file__), "shopurluq1708153781307.db")
BELGE_DIR = os.path.join(os.path.dirname(__file__), "belge")


def get_connection():
    return sqlite3.connect(DB_PATH)


def get_chapters():
    """获取所有章节"""
    conn = get_connection()
    chapters = conn.execute("SELECT * FROM t_chapter").fetchall()
    conn.close()
    return chapters


def get_questions_by_chapter(chapter_id):
    """根据章节ID获取题目"""
    conn = get_connection()
    questions = conn.execute(
        """
        SELECT label, answer, option_a, option_b, option_c, option_d, explain
        FROM t_question
        WHERE chapter_id = ?
    """,
        (chapter_id,),
    ).fetchall()
    conn.close()
    return questions


def get_all_questions():
    """获取所有题目"""
    conn = get_connection()
    questions = conn.execute("""
        SELECT id, label, chapter_id, answer, media_key
        FROM t_question
    """).fetchall()
    conn.close()
    return questions


def get_question_by_label(label):
    """根据label查询题目"""
    conn = get_connection()
    question = conn.execute(
        """
        SELECT * FROM t_question WHERE label = ?
    """,
        (label,),
    ).fetchone()
    conn.close()
    return question


def get_belge_images():
    """获取所有图片说明"""
    conn = get_connection()
    belge = conn.execute("SELECT * FROM qatnash_belge").fetchall()
    conn.close()
    return belge


def get_statistics():
    """获取统计信息"""
    conn = get_connection()
    stats = {
        "total_questions": conn.execute("SELECT COUNT(*) FROM t_question").fetchone()[
            0
        ],
        "total_images": conn.execute("SELECT COUNT(*) FROM qatnash_belge").fetchone()[
            0
        ],
        "total_chapters": conn.execute("SELECT COUNT(*) FROM t_chapter").fetchone()[0],
    }
    conn.close()
    return stats


def main():
    print("=== شوپۇرلۇق 题库统计 ===\n")

    stats = get_statistics()
    print(f"总题数: {stats['total_questions']}")
    print(f"图片数: {stats['total_images']}")
    print(f"章节数: {stats['total_chapters']}")

    print("\n=== 章节列表 ===\n")
    chapters = get_chapters()
    for c in chapters:
        print(f"{c[0]}: {c[1]} ({c[3]}题)")

    print("\n=== 图片说明示例 ===\n")
    belge = get_belge_images()[:5]
    for b in belge:
        print(f"{b[1]}: {b[2]}")

    print("\n=== 题目示例 ===\n")
    questions = get_all_questions()[:5]
    for q in questions:
        print(f"{q[1]} - 答案: {q[3]} (章节: {q[2]})")

    print("\n=== 题目详细内容 ===\n")
    q = get_question_by_label("1.1.1.6")
    if q:
        print(f"Label: {q[3]}")
        print(f"Answer: {q[8]}")
        print(f"Question (encrypted): {q[6][:30].hex() if q[6] else None}")


if __name__ == "__main__":
    main()
