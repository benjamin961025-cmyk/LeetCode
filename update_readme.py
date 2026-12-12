import json
import os
import re
import urllib.parse
import urllib.request

ROOT = "."
IGNORE_DIRS = {".git", ".github"}


def fetch_difficulty_from_leetcode(problem_num: str) -> str:
  try:
    url = "https://leetcode.com"
    query = {
        "query": """
            query problemsetQuestionList($filters: QuestionListFilterInput) {
              problemsetQuestionList: questionList(
                categorySlug: ""
                limit: 10
                skip: 0
                filters: $filters
              ) {
                questions: data {
                  frontendQuestionId: questionFrontendId
                  difficulty
                }
              }
            }
            """,
        "variables": {"filters": {"searchKeywords": problem_num}},
    }
    req = urllib.request.Request(
        url,
        data=json.dumps(query).encode("utf-8"),
        headers={
            "Content-Type": "application/json",
            "User-Agent": "Mozilla/5.0",
        },
    )
    with urllib.request.urlopen(req, timeout=5) as resp:
      data = json.loads(resp.read().decode("utf-8"))
      questions = data["data"]["problemsetQuestionList"]["questions"]
      for q in questions:
        if str(q["frontendQuestionId"]) == str(problem_num):
          return q["difficulty"].capitalize()
  except Exception:
    pass
  return "Unknown"


def detect_difficulty(problem_dir: str, problem_num: str) -> str:
  readme_path = os.path.join(problem_dir, "README.md")
  if os.path.exists(readme_path):
    with open(readme_path, "r", encoding="utf-8", errors="ignore") as f:
      content = f.read()
    match = re.search(r"\b(Easy|Medium|Hard)\b", content, re.IGNORECASE)
    if match:
      return match.group(1).capitalize()
  return fetch_difficulty_from_leetcode(problem_num)


def main():
  groups = {"Easy": [], "Medium": [], "Hard": [], "Unknown": []}

  for topic in sorted(os.listdir(ROOT)):
    topic_path = os.path.join(ROOT, topic)
    if not os.path.isdir(topic_path) or topic in IGNORE_DIRS:
      continue

    for problem in os.listdir(topic_path):
      problem_path = os.path.join(topic_path, problem)
      if not os.path.isdir(problem_path):
        continue

      num_match = re.match(r"^(\d+)\.", problem)
      num_val = int(num_match.group(1)) if num_match else 999999
      num_str = num_match.group(1) if num_match else "-"

      diff = detect_difficulty(problem_path, num_str)
      encoded_link = (
          f"./{urllib.parse.quote(topic)}/{urllib.parse.quote(problem)}"
      )

      groups[diff].append({
          "num": num_val,
          "title": problem,
          "topic": topic,
          "link": encoded_link,
      })

  for diff in groups:
    groups[diff].sort(key=lambda x: (x["num"], x["title"]))

  total = sum(len(v) for v in groups.values())
  lines = [
      "# LeetCode 刷題紀錄\n",
      (
          f"**總題數：{total}** ｜ 🟢 Easy：**{len(groups['Easy'])}** ｜ 🟡"
          f" Medium：**{len(groups['Medium'])}** ｜ 🔴"
          f" Hard：**{len(groups['Hard'])}**\n"
      ),
      "---\n",
  ]

  titles = {
      "Easy": "🟢 Easy",
      "Medium": "🟡 Medium",
      "Hard": "🔴 Hard",
      "Unknown": "⚪ 未分類",
  }

  for diff in ["Easy", "Medium", "Hard", "Unknown"]:
    items = groups[diff]
    if not items:
      continue
    lines.append(f"## {titles[diff]} ({len(items)})\n")
    lines.append("| 題號 | 題目 | 主題分類 |")
    lines.append("| :---: | :--- | :--- |")
    for item in items:
      num_display = item["num"] if item["num"] != 999999 else "-"
      lines.append(
          f"| {num_display} | [{item['title']}]({item['link']}) |"
          f" `{item['topic']}` |"
      )
    lines.append("\n")

  with open("README.md", "w", encoding="utf-8") as f:
    f.write("\n".join(lines))


if __name__ == "__main__":
  main()
