import unittest

from tools.check_progress import check_pr, is_substantive, member_passes, summarize


def make_pr(number, author, body="", reviews=(), review_comments=(), comments=()):
    def people(pairs):
        return [{"user": user, "body": text} for user, text in pairs]

    return {"number": number, "title": f"pr {number}", "author": author, "body": body,
            "reviews": people(reviews), "review_comments": people(review_comments), "comments": people(comments)}


FULL_BODY = "Closes #3\n## 변경 사항(What)\n## 변경 이유(Why)\n## 테스트/검증(How)"
LINE_COMMENT = "math_utils.py 12행: 빈 리스트가 들어오면 ZeroDivisionError가 납니다."


class TestIsSubstantive(unittest.TestCase):
    def test_rejects_lgtm_only(self):
        for text in ["LGTM", "lgtm!", "좋아요", "Looks good to me.", ""]:
            self.assertFalse(is_substantive(text), text)

    def test_accepts_line_based_comment(self):
        self.assertTrue(is_substantive(LINE_COMMENT))


class TestCheckPr(unittest.TestCase):
    def test_complete_pr_passes_every_check(self):
        pr = make_pr(5, "leader", FULL_BODY, reviews=[("member1", "")],
                     review_comments=[("member1", LINE_COMMENT), ("leader", "abc1234에서 반영했습니다")])
        self.assertTrue(all(check_pr(pr).values()))

    def test_detects_missing_issue_link_and_sections(self):
        checks = check_pr(make_pr(5, "leader", "문서 수정"))
        self.assertFalse(checks["이슈 연동"])
        self.assertFalse(checks["What/Why/How"])

    def test_lgtm_review_is_not_substantive(self):
        checks = check_pr(make_pr(5, "leader", FULL_BODY, reviews=[("member1", "LGTM")]))
        self.assertFalse(checks["실질 코멘트"])

    def test_author_comment_does_not_count_as_review(self):
        checks = check_pr(make_pr(5, "leader", FULL_BODY, review_comments=[("leader", LINE_COMMENT)]))
        self.assertFalse(checks["실질 코멘트"])
        self.assertTrue(checks["작성자 답글"])


class TestSummarize(unittest.TestCase):
    def test_counts_merged_reviewed_and_reflected_per_member(self):
        prs = [
            make_pr(1, "leader", FULL_BODY, reviews=[("member1", "")],
                    review_comments=[("member1", LINE_COMMENT), ("leader", "반영했습니다")]),
            make_pr(2, "leader", FULL_BODY, reviews=[("member1", LINE_COMMENT)]),
            make_pr(3, "member1", FULL_BODY, reviews=[("leader", LINE_COMMENT)]),
        ]
        members = summarize(prs)
        self.assertEqual(members["leader"], {"merged": [1, 2], "reviewed": [3], "reflected": [1]})
        self.assertEqual(members["member1"]["reviewed"], [1, 2])
        self.assertFalse(member_passes(members["leader"]))

    def test_member_passes_with_two_prs_two_reviews_one_reflection(self):
        self.assertTrue(member_passes({"merged": [1, 2], "reviewed": [3, 4], "reflected": [1]}))
