/**
 * 제8강 — 영광으로의 초대 (요 18~21장)   총 22장
 *
 * 한 문장 : 영광은 보는 것으로 끝나지 않고, 부름으로 끝납니다.
 *
 * 교재 다섯 Point 를 그대로 따른다
 *   Point 1  예수님의 잡히심        18:1~11
 *   Point 2  심문과 베드로의 부인    18:12~19:16
 *   Point 3  예수님의 죽으심        19:17~42
 *   Point 4  부활                 20:1~31
 *   Point 5  영광으로의 초대        21:1~25
 * 교재는 이것을 1강(수난 18~19장)과 2강(부활과 사명 20~21장)으로 묶는다
 *
 * 순서
 *   00-open          여는 장 (4)   표지 · 지난 시간 · 두문자 셋 · 오늘의 지도
 *   10-passion       1강    (9)   Point 1 · 2 · 3
 *   20-resurrection  2강    (7)   Point 4 · 5
 *   30-closing       마무리 (2)   여덟 주 정리 · 맺음
 *
 * 한 시간 분량. 소그룹 나눔 슬라이드는 두지 않는다.
 * 암송 구절 20:28, 29, 31 이 모두 본문 흐름 안에 들어 있다.
 */
module.exports = {
  id: "08",
  title: "영광으로의 초대",
  fileName: "요한복음_8강_영광으로의_초대.pptx",
  subject: "요한복음 제8과 · 요한복음 18~21장",
  palette: "slate",
  notesSize: 28,
  layoutOpts: { titleSize: 38, footer: "요한복음 OBC · 제8강 영광으로의 초대" },
  parts: [
    require("./00-open"),
    require("./10-passion"),
    require("./20-resurrection"),
    require("./30-closing"),
  ],
};
