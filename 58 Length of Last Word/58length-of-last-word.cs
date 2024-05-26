public class Solution {
    public int LengthOfLastWord(string s) {
        string wrd = "";
        bool st = false;

        for (int i = s.Length - 1; i > -1; i--) {
            if (s[i] == ' ') {
                if (st) {break;}
            } else {
                wrd += s[i];
                st = true;
            }
        }

        return wrd.Length;
    }
}