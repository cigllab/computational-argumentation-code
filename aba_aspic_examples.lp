% ============================================================
% 《밑바닥부터 이해하는 계산 논증》 6장/9장/10장 동반 파일
% ABA / ASPIC+ 미니 예제 clingo(ASP) 인코딩
%   사례 1: 도서관 대출 규정 (6장)
%   사례 2: 노점상 영업 허가 및 식중독 유발 규정 (6장 응용)
%   사례 3: 엄격 규칙 vs 철회 가능 규칙 우선순위 (9장/10장 ASPIC+ 개념)
% 실행 예:
%   clingo 0 aba_aspic_examples.lp
% ============================================================

% ------------------------------------------------------------
% 사례 1: 도서관 대출 규정 (ABA 스타일)
%   재학생이고, 연체없음 및 분실절차없음 가정이 깨지지 않으면 대출가능
% ------------------------------------------------------------
student(student_a).
student(student_b).

% 사실(fact): student_b는 반납기한이 경과함
overdue_fact(student_b).

% 가정(assumption)과 반대명제(contrary)
asm(no_overdue, S) :- student(S).
asm(no_lost_proc, S) :- student(S).

contrary(no_overdue, S) :- overdue_fact(S).
contrary(no_lost_proc, S) :- lost_report(S).

% 가정 채택: 반대명제가 도출되지 않으면 기본 가정으로 수용
holds(A, S) :- asm(A, S), not contrary(A, S).

% 추론 규칙
can_borrow(S) :- student(S), holds(no_overdue, S), holds(no_lost_proc, S).

% ------------------------------------------------------------
% 사례 2: 노점상 영업 허가 규정 (ABA 스타일)
%   관내 거주자는 위생위반없음, 민원누적없음이 유지되면 영업승인
% ------------------------------------------------------------
resident(applicant_a).
resident(applicant_b).

% 사실(fact): applicant_b에게 식중독 유발 판정이 내려짐
food_poisoning(applicant_b).

% 추론 규칙: 식중독 유발 판정은 위생 위반 처분으로 이어짐
hygiene_violation(P) :- food_poisoning(P).

% 가정과 반대명제
p_asm(no_hygiene_violation, P) :- resident(P).
p_asm(no_excess_complaint, P) :- resident(P).

p_contrary(no_hygiene_violation, P) :- hygiene_violation(P).
p_contrary(no_excess_complaint, P) :- complaint_3plus(P).

p_holds(A, P) :- p_asm(A, P), not p_contrary(A, P).

permit_approved(P) :-
    resident(P),
    p_holds(no_hygiene_violation, P),
    p_holds(no_excess_complaint, P).

% ------------------------------------------------------------
% 사례 3: ASPIC+ 미니 예제 (엄격 규칙 vs 철회 가능 규칙)
%   특별법 우선 또는 엄격 규칙이 일반 철회 가능 규칙을 이긴다.
% ------------------------------------------------------------
case_flag(emergency_permit).
general_rule(require_waiting_period).

% 철회 가능 규칙: 대기기간 요구는 긴급 허가 사유가 없을 때만 유지
defeated_rule(require_waiting_period) :- case_flag(emergency_permit).
effective_rule(R) :- general_rule(R), not defeated_rule(R).

#defined lost_report/1.
#defined complaint_3plus/1.

% 출력 지정
#show can_borrow/1.
#show permit_approved/1.
#show effective_rule/1.
