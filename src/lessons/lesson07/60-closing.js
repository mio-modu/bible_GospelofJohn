/** 제7강 · 마무리 (4장) */
const { LAYOUT } = require("../../theme");
const { rows, statement, cardGrid, scripture } = require("../../components");

module.exports = function closing(pres) {
  const C = pres.SchemeColor;
  const M = LAYOUT.MARGIN;
  pres.addSection({ title: "마무리" });
  const S = (masterName) => pres.addSlide({ masterName, sectionTitle: "마무리" });

  // ── 거함이 낳은 것 (지도 닫기)
  {
    const s = S("CONTENT");
    s.addText("거함이 낳은 것", { placeholder: "title" });
    const endY = rows(
      s,
      pres,
      [
        { tag: "열매", head: "나는 포도나무요 너희는 가지라", body: "요 15:5" },
        { tag: "사랑", head: "내가 너희를 사랑한 것 같이 너희도 서로 사랑하라", body: "요 15:12" },
        { tag: "미움", head: "세상이 너희를 미워하면 너희보다 먼저 나를 미워한 것을 알라", body: "요 15:18" },
        { tag: "보혜사", head: "내가 떠나가는 것이 너희에게 유익이라", body: "요 16:7" },
        { tag: "기쁨", head: "너희 기쁨을 빼앗을 자가 없으리라", body: "요 16:22" },
        { tag: "평안", head: "너희로 내 안에서 평안을 누리게 하려 함이라", body: "요 16:33" },
        { tag: "하나됨", head: "그들도 다 하나가 되어 우리 안에 있게 하사", body: "요 17:21" },
      ],
      { y: 1.68, headSize: 19, bodySize: 14, tagW: 1.6, gap: 0.02 }
    );
    s.addText("붙어 있는 데서 다 나왔습니다", {
      x: M, y: Math.max(6.28, endY + 0.14), w: LAYOUT.CONTENT_W, h: 0.46, margin: 0, isTextBox: true,
      fontSize: 25, bold: true, color: C.accent1, valign: "middle", objectName: "legacy",
    });
    s.addNotes(
      "강의 처음에 펼쳤던 지도를 여기서 닫는다.\n\n" +
        "15장 4절의 내 안에 거하라와 17장 21절의 우리 안에 있게 하사 사이에 무엇이 있었나. " +
        "일곱 가지가 나왔다.\n\n" +
        "순서를 보면 다 거함에서 나왔다. " +
        "붙어 있으니 열매가 달리고, 사랑이 흐르고, 세상과 부딪히고, " +
        "혼자 두지 않으시려고 보혜사를 보내시고, 빼앗기지 않는 기쁨이 생기고, " +
        "평안이 오고, 마침내 아버지와 아들 안에 들어간다.\n\n" +
        "미움이 그 목록에 들어 있는 것을 짚는다. " +
        "미움도 거함의 결과다. 붙어 있지 않으면 미움받을 일도 없다. " +
        "그러니 세상과 부딪히는 것이 잘못 살고 있다는 표시가 아니다.\n\n" +
        "오늘 다섯 Point를 구절로 빠르게 되짚어도 좋다.\n" +
        "  15:5   나를 떠나서는 아무 것도 할 수 없다 — 가지는 붙어 있을 뿐이다\n" +
        "  15:2   열매 맺는 가지도 가위를 맞는다 — 말씀이 그 가위다\n" +
        "  15:9   내 사랑 안에 거하라 — 거함은 사랑 안에 머무는 일이다\n" +
        "  15:18  세상이 너희를 미워하면 — 속한 곳이 달라서 온다\n" +
        "  16:8   죄와 의와 심판을 드러내신다 — 정죄가 아니라 화해로 가는 길이다\n" +
        "  16:22  너희 기쁨을 빼앗을 자가 없다 — 부활이 그 기쁨을 만들었다\n" +
        "  16:33  담대하라 내가 세상을 이기었노라 — 이미 끝난 일로 말씀하신다\n" +
        "  17:3   영생은 아는 것이다 — 길이가 아니라 관계다\n" +
        "  17:21  그들도 우리 안에 있게 하사 — 거함이 여기서 완성된다"
    );
  }

  // ── 한 문장으로
  {
    const s = S("CONTENT_DARK");
    s.addText("한 문장으로", { placeholder: "title" });
    statement(s, pres, {
      y: 2.3, size: 38, dark: true,
      text: "거하라 명하신 분이\n거하게 해 달라고 기도하십니다",
      sub: "내가 붙들려고 애쓰는 동안, 그분은 나를 놓고 아버지께 아뢰고 계셨습니다",
    });
    s.addNotes(
      "시작할 때 걸어 둔 문장으로 돌아온다.\n\n" +
        "15장 4절에서 내 안에 거하라 하셨다. 명령이다. " +
        "17장 21절에서 그들도 우리 안에 있게 하옵소서 하셨다. 기도다.\n\n" +
        "명령하신 분이 그 명령을 위해 기도하신다.\n\n" +
        "그래서 오늘 본문은 부담이 아니라 안심이다. " +
        "거하라는 말을 들으면 내가 해내야 하는 일처럼 느껴진다. " +
        "그런데 17장에 가 보면 그분이 그것을 놓고 기도하고 계신다.\n\n" +
        "그리고 그 기도가 그 밤에 끝나지 않았다. " +
        "히브리서 7장 25절에 지금도 살아 계셔서 우리를 위해 간구하신다고 되어 있다.\n\n" +
        "그러니 이번 주에 붙어 있으려 애쓰는 그 자리에 혼자가 아니다.\n\n" +
        "기도로 마치면서, 나눔에서 나온 불편한 자리를 한 번 더 언급한다."
    );
  }

  // ── 다음 주까지
  {
    const s = S("CONTENT");
    s.addText("다음 주까지", { placeholder: "title" });
    cardGrid(
      s,
      pres,
      [
        { tag: "1", head: "7강 소감문", body: "가장 마음에 남은 한 구절", foot: "제출 : 다음 주" },
        { tag: "2", head: "제8과 예습", body: "교재 질문 미리 답하기", foot: "" },
        { tag: "3", head: "통독", body: "요한복음 15~17장 다시", foot: "권장" },
        { tag: "4", head: "암송", body: "요한복음 15:5", foot: "필수" },
      ],
      { y: 1.86, h: 2.8, cols: 4, headSize: 23, bodySize: 18, footSize: 16 }
    );
    scripture(s, pres, {
      x: M, y: 4.92, w: LAYOUT.CONTENT_W, h: 1.92, dark: false, fontSize: 21,
      text: "나는 포도나무요 너희는 가지라 그가 내 안에, 내가 그 안에 있으면 사람이 열매를 많이 맺나니 나를 떠나서는 너희가 아무 것도 할 수 없음이라",
      ref: "요한복음 15:5 — 이번 주 암송 구절",
    });
    s.addNotes(
      "소감문은 분량보다 한 구절에 집중하게 한다.\n\n" +
        "15장 5절은 반드시 암송하게 한다. " +
        "누가, 어떻게, 왜로 끊어 외우면 쉽다. " +
        "다음 주 시작할 때 함께 외우고 시작하면 좋다.\n\n" +
        "다음 주가 마지막 8과 영광으로의 초대다. 여덟 주 과정이 끝난다는 것을 미리 알린다.\n\n" +
        "소그룹에 남길 질문 하나 — " +
        "이번 주에 내 삶에서 평안하지 않은 영역은 어디이고, 어떻게 하면 평안해지겠습니까."
    );
  }

  // ── 맺음
  {
    const s = pres.addSlide({ masterName: "COVER", sectionTitle: "마무리" });
    s.addText("제7강을 마칩니다", { placeholder: "kicker" });
    s.addText("영광 안에 거함", { placeholder: "title" });
    s.addText(
      [
        { text: "“내 안에 거하라", options: { breakLine: true } },
        { text: "나도 너희 안에 거하리라”", options: { breakLine: true } },
        { text: "요한복음 15:4", options: { bold: true, fontSize: 17 } },
      ],
      { placeholder: "body" }
    );
    s.addNotes("15장 4절을 함께 읽고 기도로 마무리한다.");
  }
};
