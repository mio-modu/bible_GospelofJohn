/** 제7강 · 중간 소그룹 나눔 — 15장을 닫고 16장으로 넘어가는 자리 */
const { LAYOUT, HEX } = require("../../theme");

module.exports = function share(pres) {
  const C = pres.SchemeColor;
  const M = LAYOUT.MARGIN;
  const s = pres.addSlide({ masterName: "SHARE", sectionTitle: "포도나무 · 15장" });

  s.addText("소그룹 나눔", { placeholder: "kicker" });
  s.addText("붙어 있습니까, 만들고 있습니까", { placeholder: "title" });

  s.addText("나는 요즘 열매를 만들려고 애쓰고 있습니까,\n붙어 있으려고 애쓰고 있습니까?", {
    x: M, y: 2.5, w: LAYOUT.CONTENT_W, h: 1.6, margin: 0, isTextBox: true,
    fontSize: 36, bold: true, color: C.background1, lineSpacingMultiple: 1.34,
    valign: "top", objectName: "q1",
  });

  s.addShape(pres.ShapeType.rect, {
    x: M, y: 4.64, w: 2.2, h: 0.028, fill: { color: HEX.accent5 }, line: { type: "none" },
    objectName: "rule",
  });

  s.addText("최근 경험 가운데 예로 들 만한 것이 있다면 나눠 주세요", {
    x: M, y: 5.0, w: LAYOUT.CONTENT_W, h: 0.46, margin: 0, isTextBox: true,
    fontSize: 21, color: C.accent6, valign: "top", objectName: "q2",
  });

  s.addText("요한복음 15:5  ·  나를 떠나서는 너희가 아무것도 할 수 없음이라", {
    x: M, y: 5.6, w: LAYOUT.CONTENT_W, h: 0.4, margin: 0, isTextBox: true,
    fontSize: 17, color: C.accent3, objectName: "ref",
  });

  s.addText("1인 1분 30초  ·  전체 12분", {
    x: M, y: 6.32, w: LAYOUT.CONTENT_W, h: 0.42, margin: 0, isTextBox: true,
    fontSize: 17, bold: true, color: C.accent1, objectName: "guide",
  });

  s.addNotes(
    "15장을 다 닫고 16장으로 넘어가기 전에 끊는다. 전체의 절반쯤 자리다.\n" +
      "포도나무를 막 지나왔으니 각자 떠오르는 장면이 있다.\n\n" +
      "두 가지를 먼저 갈라 준다\n" +
      "  · 가지는 열매를 만드는 기관이 아니다. 포도 알은 나무에서 올라온 수액이 가지를 지나간 결과다.\n" +
      "    가지가 하는 일은 통로로 남아 있는 것 하나다. 그래서 4절이 열매를 맺으라가 아니라 내 안에 거하라다.\n" +
      "  · 보는 곳이 다르다. 앞사람은 결과를 보고, 뒷사람은 연결을 본다.\n" +
      "  · 안 될 때가 다르다. 앞사람은 더 열심히 하고, 뒷사람은 어디서 끊겼는지 본다.\n" +
      "  · 잘될 때가 다르다. 앞사람은 내가 했다고 하고, 뒷사람은 수액이 흘렀다고 한다.\n" +
      "  · 열매가 없을 때가 다르다. 앞사람은 자기를 정죄하고, 뒷사람은 붙어 있는지를 본다.\n" +
      "  · 2절의 가위도 다르게 읽는다. 앞사람은 벌로 읽고, 뒷사람은 손질로 읽는다.\n" +
      "  · 끝이 다르다. 앞사람은 지쳐서 멈추고, 뒷사람은 지치면 그분께 간다.\n\n" +
      "삶으로 옮기면 이런 차이다\n" +
      "  · 새벽기도를 빠지지 않았는지로 확인하는 사람과, 그 자리에서 그분을 만났는지로 확인하는 사람\n" +
      "  · 봉사 횟수를 세는 사람과, 말씀 앞에 앉는 시간이 줄었는지 보는 사람\n" +
      "  · 전도를 몇 명 했는지 세는 사람과, 내가 먼저 붙어 있는지 보는 사람\n\n" +
      "오해 하나를 막는다\n" +
      "  열매를 무시하라는 말이 아니다. 5절은 붙어 있으면 많은 열매를 맺는다고 한다.\n" +
      "  열매는 목표가 아니라 점검표다. 목표 자리에 올려놓는 순간부터 내 힘으로 만들게 된다.\n\n" +
      "진행\n" +
      "  · 큰 질문을 던지고 잠깐 둔다. 바로 답이 나오는 질문이 아니다.\n" +
      "  · 어느 쪽이 맞다 틀리다로 몰지 않는다. 대부분 두 가지가 섞여 있다.\n" +
      "  · 예는 있으면 꺼내고 없으면 넘어간다. 억지로 만들게 하지 않는다.\n" +
      "    구체적인 장면이 하나 나오면 그 다음 사람이 쉽게 따라 꺼낸다.\n" +
      "  · 12분 타이머. 전체 나눔은 1~2명, 1분. 여기서 늘어지면 16장과 17장이 통째로 밀린다.\n\n" +
      "의도\n" +
      "  전반부가 줄곧 너희는 가지라였다. 그 말을 각자에게 되돌리는 자리다.\n" +
      "  이 밤은 열매가 하나도 보이지 않던 밤이다. 몇 시간 뒤 제자들이 다 흩어진다.\n" +
      "  그런 밤에 기쁨과 열매를 말씀하셨다. 열매가 내 성과가 아니라는 증거다.\n\n" +
      "마무리 한마디\n" +
      "  애쓰는 방향이 바뀌면 지치는 자리도 바뀐다.\n" +
      "  그 붙어 있음을 혼자 하지 않게 하시려고, 다음 장에서 보혜사를 보내신다.\n\n" +
      "질문을 바꾸고 싶으면 이 네 가지를 쓸 수 있다.\n" +
      "  대안 1  가정, 직장, 교회 가운데 내가 믿음을 가장 타협하기 쉬운 자리는 어디이고 무엇이 두려운가\n" +
      "  대안 2  지금 내 삶에서 깎이고 있다고 느끼는 자리가 있다면 어디인가\n" +
      "  교재 Q2  세상에서 어떤 때 편안하고 어떤 때 불편한가\n" +
      "  교재 Q1  고전 13장의 사랑 가운데 나에게 가장 부족한 것은 무엇인가"
  );
};
