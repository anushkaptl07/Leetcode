class Solution {
    public int ans(int s)
    {
        int y=0;
        while(s!=0)
        {
            y += s%10;
            s /= 10;
        }
        return y;
    }

    public long countPairs(int[] nums, int d) {
        long a = 0;
        HashMap<Integer, Integer> mp = new HashMap<>();

        for(int i=d;i<nums.length;i++)
        {
            int sum = ans(nums[i-d]);

            mp.put(sum, mp.getOrDefault(sum, 0)+1);

            int curr = ans(nums[i]);

            a += mp.getOrDefault(curr, 0);
        }

        return a;
    }
}