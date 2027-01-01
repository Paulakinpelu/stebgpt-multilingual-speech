"""WER/CER and Yoruba tone-error evaluation."""
import unicodedata
def _edit(a,b):
    dp=list(range(len(b)+1))
    for i,ca in enumerate(a,1):
        prev,dp[0]=dp[0],i
        for j,cb in enumerate(b,1):
            cur=dp[j]; dp[j]=min(dp[j]+1,dp[j-1]+1,prev+(ca!=cb)); prev=cur
    return dp[-1]
def cer(ref,hyp): return _edit(ref,hyp)/max(len(ref),1)
def wer(ref,hyp):
    r,h=ref.split(),hyp.split(); return _edit(r,h)/max(len(r),1)
def strip_tones(s):
    return "".join(c for c in unicodedata.normalize("NFD",s) if c not in "\u0300\u0301\u0304")
def tone_error(ref,hyp):
    """Share of tone marks wrong/missing: tone-sensitive CER minus tone-insensitive CER, floored at 0."""
    return max(0.0, cer(ref,hyp)-cer(strip_tones(ref),strip_tones(hyp)))
