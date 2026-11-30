class Solution {
    public String discountPrices(String sentence, int discount) {
        double dis = discount/100.0;
        String[] arr = sentence.split(" ");
        for(int i=0;i<arr.length;i++)
        {
            String s = arr[i];
            if(s.charAt(0)=='$' && s.length() > 1 && s.substring(1).matches("\\d+"))
            {
                
                double m = Double.parseDouble(s.substring(1));
                double d= m-(m*dis);
                StringBuilder sb = new StringBuilder("$");
                sb.append(String.format("%.2f", d));
                arr[i] = sb.toString();
            }
        }

      return String.join(" ", arr);
    }
}