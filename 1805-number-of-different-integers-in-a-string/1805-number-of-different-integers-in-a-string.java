class Solution {
    public int numDifferentIntegers(String word) {
        String[] arr = word.split("[qwertyuiopasdfghjklzxcvbnm]");
        Set<String> a = new HashSet<>();

        for(String s : arr)
        {
            if(!s.isEmpty())
            {
                s = s.replaceFirst("^0+(?!$)", "");
                a.add(s);
            }
        }

        return a.size();
    }
}