/** 제7강 · 중간 소그룹 나눔 — 15장을 닫고 16장으로 넘어가는 자리 */
const { LAYOUT, HEX } = require("../../theme");

module.exports = function share(pres) {
  const C = pres.SchemeColor;
  const M = LAYOUT.MARGIN;
  const s = pres.addSlide({ masterName: "SHARE", sectionTitle: "포도나무 · 15장" });

  s.addText("소그룹 나눔", { placeholder: "kicker" });
  s.addText("편안한 자리, 불편한 자리", { placeholder: "title" });

  s.addText("세상에서 나는 어떤 때 편안하고,\n어떤 때 불편합니까?", {
    x: M, y: 2.5, w: LAYOUT.CONTENT_W, h: 1.6, margin: 0, isTextBox: true,
    fontSize: 36, bold: true, color: C.background1, lineSpacingMultiple: 1.34,
    valign: "top", objectName: "q1",
  });

  s.addShape(pres.ShapeType.rect, {
    x: M, y: 4.64, w: 2.2, h: 0.028, fill: { color: HEX.accent5 }, line: { type: "none" },
    objectName: "rule",
  });

  s.addText("그리고 고린도전서 13장의 사랑 가운데 나에게 가장 부족한 것은 무엇입니까?", {
    x: M, y: 5.0, w: LAYOUT.CONTENT_W, h: 0.46, margin: 0, isTextBox: true,
    fontSize: 21, color: C.accent6, valign: "top", objectName: "q2",
  });

  s.addText("요한복음 15:19  ·  너희는 세상에 속한 자가 아니요", {
    x: M, y: 5.6, w: LAYOUT.CONTENT_W, h: 0.4, margin: 0, isTextBox: true,
    fontSize: 17, color: C.accent3, objectName: "ref",
  });

  s.addText("조장이 먼저  ·  1인 1분 30초  ·  전체 12분", {
    x: M, y: 6.32, w: LAYOUT.CONTENT_W, h: 0.42, margin: 0, isTextBox: true,
    fontSize: 17, bold: true, color: C.accent1, objectName: "guide",
  });

  s.addNotes(
    "15장을 다 닫고 16장으로 넘어가기 전에 끊는다. 전체의 절반쯤 자리다.\n" +
      "포도나무와 세상의 미움을 막 지나왔으니 각자 떠오르는 장면이 있다.\n\n" +
      "진행\n" +
      "  · 첫 질문이 이 나눔의 핵심이다. 불편한 자리가 곧 세상과 부딪히는 자리다.\n" +
      "  · 편안한 쪽부터 말하게 하면 입이 쉽게 열린다. 그 다음 불편한 쪽으로 간다.\n" +
      "  · 두 번째 질문은 시간이 남는 조만 한다. 고전 13장 4절에서 7절을 읽고 하나만 고른다.\n" +
      "  · 조장이 먼저 30초. 그 길이가 그 조의 기준이 된다.\n" +
      "  · 12분 타이머. 전체 나눔은 1~2명, 1분. 여기서 늘어지면 16장과 17장이 통째로 밀린다.\n\n" +
      "의도\n" +
      "  세상의 미움을 교리로만 들으면 남의 이야기가 된다.\n" +
      "  순교까지 가지 않아도 우리는 매일 작은 불편을 만난다. 그 지점을 각자 말로 꺼내게 한다.\n" +
      "  불편한 자리를 말하고 나면 16장의 보혜사가 다르게 들린다.\n" +
      "  혼자 두지 않으시려고 성령님을 보내신다는 말씀이 그 다음에 바로 온다.\n\n" +
      "마무리 한마디\n" +
      "  불편한 자리가 잘못 살고 있다는 표시가 아니다. 속한 곳이 다르다는 표시다.\n" +
      "  그 자리에 혼자 서 있지 않다는 것을 이제 16장에서 본다.\n\n" +
      "질문을 바꾸고 싶으면 이 두 가지를 쓸 수 있다.\n" +
      "  대안 1  믿음을 타협했던 자리가 있다면 어디였습니까. 가정, 직장, 교회 가운데 어디입니까?\n" +
      "  대안 2  내 주위에 신앙의 영적 추억이 남아 있는 사람은 누구입니까?"
  );
};
