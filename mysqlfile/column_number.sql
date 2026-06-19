USE cwru ;

SELECT label, COUNT(*) as sample_count 
FROM bearing_vibration 
GROUP BY label 
ORDER BY sample_count DESC;