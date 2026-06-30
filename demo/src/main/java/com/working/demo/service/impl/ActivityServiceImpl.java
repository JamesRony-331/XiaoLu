package com.working.demo.service.impl;

import com.working.demo.entity.po.ActivityPO;
import com.working.demo.entity.vo.activity.ActivityVO;
import com.working.demo.exception.BusinessException;
import com.working.demo.mapper.ActivityMapper;
import com.working.demo.service.ActivityService;
import com.working.demo.utils.StringTools;
import org.springframework.stereotype.Service;

import javax.annotation.Resource;
import java.math.BigDecimal;
import java.time.LocalDateTime;
import java.time.format.DateTimeFormatter;
import java.util.ArrayList;
import java.util.List;
import java.util.Objects;

@Service
public class ActivityServiceImpl implements ActivityService {

    private static final DateTimeFormatter DATE_TIME_FORMATTER = DateTimeFormatter.ofPattern("yyyy.M.d HH:mm");

    @Resource
    private ActivityMapper activityMapper;

    @Resource
    private com.working.demo.mapper.ActivityRegistrationMapper activityRegistrationMapper;

    @Override
    public List<ActivityVO> list(Integer limit, String keyword, String status) {
        List<ActivityPO> activities = activityMapper.selectActiveList(keyword);
        List<ActivityVO> result = new ArrayList<>();
        for (ActivityPO activity : activities) {
            ActivityVO vo = toVO(activity, null);
            if (!StringTools.isEmpty(status) && !"all".equals(status)
                    && !Objects.equals(status, vo.getStatusCode())) {
                continue;
            }
            result.add(vo);
            if (limit != null && limit > 0 && result.size() >= limit) {
                break;
            }
        }
        return result;
    }

    @Override
    public ActivityVO detail(String activityId, Integer userId) {
        if (StringTools.isEmpty(activityId)) {
            throw new BusinessException("活动ID不能为空");
        }
        ActivityPO activity = activityMapper.selectByActivityId(activityId);
        if (activity == null) {
            throw new BusinessException("活动不存在或已下架");
        }
        Boolean userRegistered = null;
        if (userId != null) {
            userRegistered = false;
            com.working.demo.entity.po.ActivityRegistrationPO registration =
                    activityRegistrationMapper.selectByUserIdAndActivityId(userId, activityId);
            if (registration != null && Objects.equals(registration.getStatus(), 1)) {
                userRegistered = true;
            }
        }
        return toVO(activity, userRegistered);
    }

    private ActivityVO toVO(ActivityPO activity, Boolean userRegistered) {
        ActivityVO vo = new ActivityVO();
        vo.setId(activity.getId());
        vo.setActivityId(activity.getActivityId());
        vo.setTitle(activity.getTitle());
        vo.setCoverImage(activity.getCoverImage());
        vo.setStartTime(activity.getStartTime());
        vo.setEndTime(activity.getEndTime());
        vo.setSignupStartTime(activity.getSignupStartTime());
        vo.setSignupEndTime(activity.getSignupEndTime());
        vo.setDateText(formatDateText(activity));
        vo.setSignupDateText(formatSignupDateText(activity));
        vo.setAddress(activity.getAddress());
        vo.setTargetUser(activity.getTargetUser());
        vo.setContactName(activity.getContactName());
        vo.setContactPhone(activity.getContactPhone());
        vo.setAmount(activity.getAmount());
        vo.setPriceText(formatPriceText(activity.getAmount()));
        vo.setSignupCount(activity.getSignupCount());
        vo.setSignupLimit(activity.getSignupLimit());
        vo.setCountText(activity.getSignupCount() + "/" + activity.getSignupLimit() + "人");
        vo.setRemainingCount(Math.max(activity.getSignupLimit() - activity.getSignupCount(), 0));
        vo.setFull(activity.getSignupLimit() > 0 && activity.getSignupCount() >= activity.getSignupLimit());
        fillStatus(activity, vo);
        vo.setUserRegistered(userRegistered);
        fillButton(vo);
        vo.setDescription(activity.getDescription());
        vo.setRule(activity.getRule());
        vo.setVariant(activity.getVariant());
        return vo;
    }

    private void fillStatus(ActivityPO activity, ActivityVO vo) {
        LocalDateTime now = LocalDateTime.now();
        if (activity.getStartTime() != null && now.isBefore(activity.getStartTime())) {
            vo.setStatusCode("not_started");
            vo.setStatusText("未开始");
            vo.setEnded(false);
            return;
        }
        if (activity.getEndTime() != null && now.isAfter(activity.getEndTime())) {
            vo.setStatusCode("ended");
            vo.setStatusText("已结束");
            vo.setEnded(true);
            return;
        }
        vo.setStatusCode("ongoing");
        vo.setStatusText("进行中");
        vo.setEnded(false);
    }

    private void fillButton(ActivityVO vo) {
        boolean signed = Boolean.TRUE.equals(vo.getUserRegistered());
        if (Boolean.TRUE.equals(vo.getEnded())) {
            vo.setCanRegister(false);
            vo.setCanCancel(false);
            vo.setButtonText("活动已结束");
        } else if (signed) {
            vo.setCanRegister(false);
            vo.setCanCancel(true);
            vo.setButtonText("取消报名");
        } else if (Boolean.TRUE.equals(vo.getFull())) {
            vo.setCanRegister(false);
            vo.setCanCancel(false);
            vo.setButtonText("名额已满");
        } else {
            vo.setCanRegister(true);
            vo.setCanCancel(false);
            vo.setButtonText("立即报名");
        }
    }

    private String formatDateText(ActivityPO activity) {
        if (activity.getStartTime() == null || activity.getEndTime() == null) {
            return "";
        }
        return DATE_TIME_FORMATTER.format(activity.getStartTime()) + " - "
                + DATE_TIME_FORMATTER.format(activity.getEndTime());
    }

    private String formatSignupDateText(ActivityPO activity) {
        if (activity.getSignupStartTime() == null || activity.getSignupEndTime() == null) {
            return "";
        }
        return DATE_TIME_FORMATTER.format(activity.getSignupStartTime()) + " - "
                + DATE_TIME_FORMATTER.format(activity.getSignupEndTime());
    }

    private String formatPriceText(BigDecimal amount) {
        if (amount == null || BigDecimal.ZERO.compareTo(amount) == 0) {
            return "免费";
        }
        return "¥" + amount.stripTrailingZeros().toPlainString();
    }
}
