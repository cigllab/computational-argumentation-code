% ============================================================
% 《밑바닥부터 이해하는 계산 논증》 한국어판 v2 — 14장 동반 파일
% Dung 추상 논증 프레임워크(AF) clingo(ASP) 인코딩 + 테스트 인스턴스
% 실행 예:
%   clingo 0 af_encoding.lp
%   clingo 0 af_encoding.lp -c sem=complete
%   clingo 0 af_encoding.lp -c sem=preferred --enum-mode=domRec --heuristic=Domain
%   clingo 0 af_encoding.lp -c sem=stable
% ============================================================

#const sem = stable.

% ------------------------------------------------------------
% 1. 테스트 인스턴스 (기본: 부동 결론 그래프)
%    a <-> b, a -> c, b -> c, c -> d
% ------------------------------------------------------------
arg(a). arg(b). arg(c). arg(d).
att(a, b). att(b, a).
att(a, c). att(b, c).
att(c, d).

% ------------------------------------------------------------
% 2. 생성(Guess): 각 논증에 대해 수용(in) 또는 배제(out) 선택
% ------------------------------------------------------------
in(X) :- arg(X), not out(X).
out(X) :- arg(X), not in(X).

% ------------------------------------------------------------
% 3. 무충돌(Conflict-free) 제약
%    수용된 두 논증 사이에 공격이 존재할 수 없다.
% ------------------------------------------------------------
:- in(X), in(Y), att(X, Y).

% ------------------------------------------------------------
% 4. 공격받음(defeated)과 방어(defended) 정의
% ------------------------------------------------------------
defeated(X) :- in(Y), att(Y, X).

% X를 공격하는 모든 Y가 수용 집합에 의해 defeated되면 X는 방어됨
not_defended(X) :- att(Y, X), not defeated(Y).
defended(X) :- arg(X), not not_defended(X).

% ------------------------------------------------------------
% 5. 허용 가능성(Admissible) 및 의미론별 제약
% ------------------------------------------------------------
% 허용 가능성: 수용된 모든 논증은 방어되어야 한다.
:- in(X), not_defended(X).

% 완전 확장(complete): 방어된 논증은 반드시 수용해야 한다.
:- arg(X), defended(X), out(X), sem = complete.
:- arg(X), defended(X), out(X), sem = preferred.

% 선호 확장(preferred): clingo --enum-mode=domRec --heuristic=Domain 옵션과 함께
%                      in/1 원소 집합이 극대(subset-maximal)인 완전 확장만 열거한다.
#heuristic in(X) : arg(X), sem = preferred. [1, true]

% 안정 확장(stable): 배제된 모든 논증은 수용 집합으로부터 공격받아야 한다.
:- out(X), not defeated(X), sem = stable.

#show in/1.
