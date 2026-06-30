package com.working.demo.service.impl;

import com.working.demo.entity.dto.activity.ActivityCancelDTO;
import com.working.demo.entity.dto.activity.ActivityRegisterDTO;
import com.working.demo.entity.po.ActivityPO;
import com.working.demo.entity.po.ActivityRegistrationPO;
import com.working.demo.entity.vo.activity.ActivityRegistrationVO;
import com.working.demo.exception.BusinessException;
import com.working.demo.mapper.ActivityMapper;
import com.working.demo.mapper.ActivityRegistrationMapper;
import com.working.demo.service.ActivityRegistrationService;
import org.springframework.stereotype.Service;
import org.springframework.transaction.annotation.Transactional;

import javax.annotation.Resource;
import java.time.LocalDateTime;
import java.time.format.DateTimeFormatter;
import java.util.ArrayList;
import java.util.List;
import java.util.Objects;

@Service
public class ActivityRegistrationServiceImpl implements ActivityRegistrationService {

    private static final Integer STATUS_CANCELED = 0;

    private static final Integer STATUS_REGISTERED = 1;

    private static final DateTimeFormatter DATE_TIME_FORMATTER = DateTimeFormatter.ofPattern("yyyy.M.d HH:mm");

    @Resource
    private ActivityRegistrationMapper activityRegistrationMapper;

    @Resource
    private ActivityMapper activityMapper;

    @Override
    @Transactional(rollbackFor = Exception.class)
    public ActivityRegistrationVO register(Integer userId, ActivityRegisterDTO registerDTO) {
        ActivityPO activity = activityMapper.selectByActivityId(registerDTO.getActivityId());
        if (activity == null) {
            throw new BusinessException("活动不存在或已下架");
        }
        checkActivityCanRegister(activity);

        ActivityRegistrationPO registration = activityRegistrationMapper.selectByUserIdAndActivityId(
                userId,
                registerDTO.getActivityId()
        );

        if (registration != null && Objects.equals(registration.getStatus(), STATUS_REGISTERED)) {
            throw new BusinessException("请勿重复报名");
        }

        if (activity.getSignupLimit() != null && activity.getSignupCount() != null
                && activity.getSignupCount() >= activity.getSignupLimit()) {
            throw new BusinessException("活动名额已满");
        }

        if (registration == null) {
            registration = buildRegistration(userId, registerDTO, activity);
            activityRegistrationMapper.insert(registration);
            increaseSignupCount(registerDTO.getActivityId());
            return toVO(registration);
        }

        fillRegistration(registration, registerDTO, activity);
        registration.setStatus(STATUS_REGISTERED);
        activityRegistrationMapper.updateToRegistered(registration);
        increaseSignupCount(registerDTO.getActivityId());
        registration.setCancelTime(null);
        return toVO(registration);
    }

    @Override
    @Transactional(rollbackFor = Exception.class)
    public ActivityRegistrationVO cancel(Integer userId, ActivityCancelDTO cancelDTO) {
        ActivityRegistrationPO registration = activityRegistrationMapper.selectByUserIdAndActivityId(
                userId,
                cancelDTO.getActivityId()
        );

        if (registration == null || Objects.equals(registration.getStatus(), STATUS_CANCELED)) {
            throw new BusinessException("未找到可取消的报名记录");
        }

        ActivityPO activity = activityMapper.selectByActivityId(cancelDTO.getActivityId());
        if (activity != null && activity.getEndTime() != null && LocalDateTime.now().isAfter(activity.getEndTime())) {
            throw new BusinessException("活动已结束，不能取消报名");
        }

        activityRegistrationMapper.cancelByUserIdAndActivityId(userId, cancelDTO.getActivityId());
        decreaseSignupCount(cancelDTO.getActivityId());
        registration.setStatus(STATUS_CANCELED);
        registration.setCancelTime(LocalDateTime.now());
        return toVO(registration);
    }

    @Override
    public List<ActivityRegistrationVO> listByUserId(Integer userId) {
        List<ActivityRegistrationPO> registrations = activityRegistrationMapper.selectListByUserId(userId);
        List<ActivityRegistrationVO> result = new ArrayList<>();
        for (ActivityRegistrationPO registration : registrations) {
            result.add(toVO(registration));
        }
        return result;
    }

    private ActivityRegistrationPO buildRegistration(Integer userId, ActivityRegisterDTO registerDTO, ActivityPO activity) {
        ActivityRegistrationPO registration = new ActivityRegistrationPO();
        registration.setUserId(userId);
        fillRegistration(registration, registerDTO, activity);
        registration.setStatus(STATUS_REGISTERED);
        return registration;
    }

    private void fillRegistration(ActivityRegistrationPO registration, ActivityRegisterDTO registerDTO, ActivityPO activity) {
        registration.setActivityId(registerDTO.getActivityId());
        registration.setActivityTitle(activity.getTitle());
        registration.setAttendeeName(registerDTO.getAttendeeName());
        registration.setAttendeePhone(registerDTO.getAttendeePhone());
        registration.setPaymentMethod(registerDTO.getPaymentMethod());
        registration.setAmount(activity.getAmount());
        registration.setRemark(registerDTO.getRemark());
    }

    private void checkActivityCanRegister(ActivityPO activity) {
        LocalDateTime now = LocalDateTime.now();
        if (activity.getEndTime() != null && now.isAfter(activity.getEndTime())) {
            throw new BusinessException("活动已结束，不能报名");
        }
        if (activity.getSignupStartTime() != null && now.isBefore(activity.getSignupStartTime())) {
            throw new BusinessException("报名未开始");
        }
        if (activity.getSignupEndTime() != null && now.isAfter(activity.getSignupEndTime())) {
            throw new BusinessException("报名已结束");
        }
    }

    private void increaseSignupCount(String activityId) {
        if (activityMapper.updateSignupCount(activityId, 1) == 0) {
            throw new BusinessException("活动名额已满");
        }
    }

    private void decreaseSignupCount(String activityId) {
        if (activityMapper.updateSignupCount(activityId, -1) == 0) {
            throw new BusinessException("取消报名失败");
        }
    }

    private ActivityRegistrationVO toVO(ActivityRegistrationPO registration) {
        ActivityRegistrationVO vo = new ActivityRegistrationVO();
        vo.setId(registration.getId());
        vo.setUserId(registration.getUserId());
        vo.setActivityId(registration.getActivityId());
        vo.setActivityTitle(registration.getActivityTitle());
        vo.setAttendeeName(registration.getAttendeeName());
        vo.setAttendeePhone(registration.getAttendeePhone());
        vo.setPaymentMethod(registration.getPaymentMethod());
        vo.setAmount(registration.getAmount());
        vo.setRemark(registration.getRemark());
        vo.setStatus(registration.getStatus());
        vo.setStatusName(Objects.equals(registration.getStatus(), STATUS_REGISTERED) ? "已报名" : "已取消");
        vo.setCreateTime(registration.getCreateTime());
        vo.setUpdateTime(registration.getUpdateTime());
        vo.setCancelTime(registration.getCancelTime());
        vo.setActivityDateText(formatActivityDateText(registration));
        vo.setActivityAddress(registration.getActivityAddress());
        return vo;
    }

    private String formatActivityDateText(ActivityRegistrationPO registration) {
        if (registration.getActivityStartTime() == null || registration.getActivityEndTime() == null) {
            return "";
        }
        return DATE_TIME_FORMATTER.format(registration.getActivityStartTime()) + " - "
                + DATE_TIME_FORMATTER.format(registration.getActivityEndTime());
    }
}
