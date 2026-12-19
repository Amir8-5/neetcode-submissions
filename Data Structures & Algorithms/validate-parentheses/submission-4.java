class Solution {
    public boolean isValid(String s) {
        Deque<Character> stack = new ArrayDeque<>();

        char[] opening = {'{', '[', '('};
        Map<Character,Character> match = Map.of(
            '(', ')',
            '[', ']',
            '{', '}'
        );
        if (s.length() == 1) {
            return false;
        }

        for (char c: s.toCharArray()) {
            if (match.containsKey(c)) {
                stack.push(c);
            } else {
                if (stack.size() == 0) {
                    return false;
                }
                if (match.get(stack.peek()) == c){
                    stack.pop();
                } else{
                    return false;
                }
            }
        }

        return (stack.size() == 0);
    }
}
