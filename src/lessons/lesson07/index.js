/**
 * 제7강 — 영광 안에 거함 (요 15~17장)   총 40장
 *
 * 한 문장 : 거하라 명하신 분이, 거하게 해 달라고 기도하십니다.
 *
 * 구조 : 명령과 기도
 *   15:4   내 안에 거하라                 — 제자들을 향한 명령
 *   17:21  그들도 우리 안에 있게 하사      — 아버지를 향한 기도
 *   그 사이에 있는 것 — 열매 · 사랑 · 미움 · 보혜사 · 기쁨 · 평안 · 하나됨
 *
 * 순서
 *   00-open      여는 장 (4)   표지 · 지난 주 · 암송 · 오늘의 지도
 *   10-abide     Point 1 (8)   영광 안에 거함            15:1~17
 *   20-cost      Point 2 (5)   영광의 대가              15:18~16:4
 *   25-share     나눔   (1)   편안한 자리, 불편한 자리
 *   30-spirit    Point 3 (6)   영광을 나타내시는 성령님   16:5~15
 *   40-reward    Point 4 (6)   영광의 보상              16:16~33
 *   50-prayer    Point 5 (6)   기도를 통한 영광으로의 여정 17:1~26
 *   60-closing   마무리 (4)   거함이 낳은 것 · 한 문장 · 다음 주까지 · 맺음
 *
 * 원칙 : 슬라이드에는 핵심 문구만, 강의 설명은 전부 발표자 노트에.
 *        구간마다 말씀만 크게 띄우는 장(verse)을 넣어 호흡을 끊는다.
 */
module.exports = {
  id: "07",
  title: "영광 안에 거함",
  fileName: "요한복음_7강_영광_안에_거함.pptx",
  subject: "요한복음 제7과 · 요한복음 15~17장",
  palette: "slate",
  notesSize: 28, // 슬라이드 노트 보기·발표자 보기 기준. 편집 화면 메모판은 이 값을 무시한다
  layoutOpts: { titleSize: 38, footer: "요한복음 OBC · 제7강 영광 안에 거함" },
  parts: [
    require("./00-open"),
    require("./10-abide"),
    require("./20-cost"),
    require("./25-share"),
    require("./30-spirit"),
    require("./40-reward"),
    require("./50-prayer"),
    require("./60-closing"),
  ],
};
